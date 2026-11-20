"""Install the Git HEAD archive with the real OpenClaw CLI, without touching the active profile."""
import json
import os
import re
import subprocess
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "pstack-openclaw"


def smoke(temp):
    # Exercise the same artifact as the documented installation, not a checkout
    # from which the CLI could discover workspace skills even without a plugin.
    archive = temp / "bundle.tar.gz"
    subprocess.run(
        ["git", "archive", "--format=tar.gz", f"--prefix={PLUGIN}/", "-o", archive, "HEAD^{tree}"],
        cwd=ROOT, check=True,
    )
    with tarfile.open(archive) as bundle:
        names = {m.name.rsplit("/", 2)[1] for m in bundle.getmembers()
                 if re.fullmatch(rf"{PLUGIN}/skills/[^/]+/SKILL\.md", m.name)}
    state = temp / "state"
    env = {key: value for key, value in os.environ.items() if not key.startswith("OPENCLAW_")}
    env.update(OPENCLAW_HOME=str(temp), OPENCLAW_STATE_DIR=str(state),
               OPENCLAW_CONFIG_PATH=str(state / "openclaw.json"))

    def cli(*args):
        result = subprocess.run(["openclaw", *args], cwd=temp, env=env, text=True, capture_output=True)
        if result.returncode:
            raise RuntimeError(result.stderr or result.stdout)
        return result.stdout

    cli("plugins", "install", "--force", "--accept-capabilities", str(archive))
    plugin = json.loads(cli("plugins", "inspect", PLUGIN, "--json"))
    if plugin["plugin"]["status"] != "loaded" or plugin["bundleCapabilities"] != ["skills"]:
        raise RuntimeError(f"Expected a loaded skills-only bundle: {plugin['plugin']['status']}")
    rows = json.loads(cli("skills", "list", "--json"))["skills"]
    available = {s["name"] for s in rows if s["eligible"] and s["userInvocable"]}
    if names - available:
        raise RuntimeError(f"Undiscoverable skills: {sorted(names - available)}")

    installed = Path(plugin["plugin"]["source"]).resolve()
    if not installed.is_relative_to(state):
        raise RuntimeError(f"Not an isolated install: {installed}")
    for name in ("poteto-mode", "setup-pstack", "swarm", "reflect", "setup-benny",
                 "triage-issue-reports", "reproduce-and-fix-issues"):
        path = Path(json.loads(cli("skills", "info", name, "--json"))["filePath"]).resolve()
        if path != installed / "skills" / name / "SKILL.md":
            raise RuntimeError(f"{name} resolved outside the installed bundle: {path}")

    router = installed / "skills" / "poteto-mode"
    playbooks = list((router / "playbooks").glob("*.md"))
    links = set(re.findall(r"\]\((playbooks/[^)]+\.md)\)", (router / "SKILL.md").read_text()))
    if not playbooks or links != {p.relative_to(router).as_posix() for p in playbooks}:
        raise RuntimeError("The router and the installed playbooks disagree")
    # Walking Markdown links also catches resources lost when flattening Benny
    # for Agent Plugins discovery. Model-checker fixture reports are raw data.
    for doc in installed.rglob("*.md"):
        if "test" in doc.relative_to(installed).parts:
            continue
        for href in re.findall(r"\]\(([^)\s]+)\)", doc.read_text()):
            target = href.split("#", 1)[0]
            if target and not re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                if not (doc.parent / target).exists():
                    raise RuntimeError(f"Broken local link in {doc.relative_to(installed)}: {href}")
    print(f"{PLUGIN}: {len(names)} installable skills; {len(playbooks)} routed playbooks; resources resolved.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="pstack-smoke-") as folder:
        smoke(Path(folder).resolve())
