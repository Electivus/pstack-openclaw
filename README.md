# pstack para OpenClaw

Port do [pstack 0.15.51, de Lauren Tan](https://github.com/cursor/plugins/tree/e8c120c934bfba4e95da2644a9fa573181c92bff/pstack). O **poteto-mode** escolhe um de 22 playbooks e aciona as skills que a tarefa exige. O OpenClaw cuida das sessões, das permissões, do histórico, do aprendizado e das ferramentas de execução.

## Instalar e usar

O repositório é público. Em uma máquina com o OpenClaw (testado em **2026.12.5**):

```sh
git clone https://github.com/Electivus/pstack-openclaw.git
cd pstack-openclaw
git archive --prefix=pstack-openclaw/ --format=tar.gz -o ../pstack-openclaw.tar.gz 'HEAD^{tree}'
openclaw plugins install --force --accept-capabilities ../pstack-openclaw.tar.gz
openclaw plugins inspect pstack-openclaw
openclaw skills info poteto-mode
```

Se já tiver o clone, atualize-o com `git pull --ff-only` e repita a partir de `git archive`. Empacote a **árvore** com `git archive`, não o tarball que o GitHub gera para um commit ou release: esse tarball traz um cabeçalho PAX global que o OpenClaw recusa. O arquivo gerado contém só o commit, sem histórico Git, dependências de desenvolvimento ou configurações locais. O CLI exige `--force` para confirmar esta fonte local fora do ClawHub; numa atualização, ele substitui a **cópia instalada**. A única capacidade declarada pelo pacote é fornecer skills: não instala serviços, MCP, hooks ou agendamentos.

Na conversa, selecione a skill no menu **$** ou envie:

```text
$poteto_mode Investigue por que o contador volta a zero ao reconectar. Não altere o código.
$setup_pstack Configure os modelos disponíveis para implementação e revisão.
$swarm Revise em paralelo estes dois módulos e mostre a evidência de cada conclusão.
```

Não é preciso configurar modelos para começar. Use `$poteto_help` para escolher uma skill. Os nomes dos diretórios usam hífens; a interface normaliza nomes de comando com sublinhados.

## O que foi portado

| Caso | Onde começar |
| --- | --- |
| Investigar, desenhar, implementar, medir, testar, preparar PR ou acompanhar CI | [Router e índice dos 22 playbooks](skills/poteto-mode/SKILL.md) |
| Comparar implementações ou dividir uma revisão | [Arena](skills/arena/SKILL.md), [Swarm](skills/swarm/SKILL.md), [Interrogate](skills/interrogate/SKILL.md) |
| Retomar trabalho, registrar decisões e transformar correções em melhorias | [Recall](skills/recall/SKILL.md), [Show me your work](skills/show-me-your-work/SKILL.md), [Reflect](skills/reflect/SKILL.md) |
| Verificar uma UI, um modelo formal ou uma prova | [Verification skill](skills/create-verification-skill/SKILL.md), [Statechart (TLA+ e Lean 4)](skills/statechart/SKILL.md) |
| Achar os termos certos para o problema ou enxugar instruções para agentes | [Reframe](skills/reframe/SKILL.md), [No prose](skills/no-prose/SKILL.md) |
| Preparar triagem de relatos e correções com o Benny | [Setup Benny](skills/setup-benny/SKILL.md), [configuração e limites](automations/benny/README.md) |

Inclui as **60 skills** principais (24 de princípios) e as **3 do Benny**, os papéis de [implementação](agents/poteto-agent.md) e [revisão de comentários](agents/comment-sicko.md), o observador de PRs, o auditor de worktrees e os auxiliares de registro e modelagem. O Benny fica inativo até que sua origem de eventos, integrações e escopo sejam configurados. Não existe integração implícita com Slack, tracker ou Cursor.

## Sessões visíveis e aprendizado

Toda delegação do port usa `sessions_spawn` com `runtime: "subagent"`, `visible: true` e `cleanup: "keep"`. Quem conduz o playbook mantém a responsabilidade pelo resultado e lança a revisão independente quando ela cabe. Uma nova rodada usa uma **nova subsessão** por padrão. Retome a anterior só quando depender de estado difícil de transferir, como alterações não commitadas ou um processo ativo. Para trabalhos independentes que escrevem código, use worktrees do projeto registrado. Veja o [contrato de execução](skills/poteto-mode/references/openclaw.md) para um exemplo.

As subsessões visíveis desta versão recebem chaves `:dashboard:`, diferentes das chaves ocultas `:subagent:`. **Podem participar do aprendizado automático** quando o Workshop está disponível e os critérios de revisão são atendidos; uma execução não garante uma nova skill. O retorno à sessão principal inclui o que foi verificado e, se houve uma lição reaproveitável, onde ela já foi registrada. Não há um banco de memória paralelo.

## Perfis isolados

O pacote funciona sem criar agentes automaticamente. Para separar identidades, use os modelos de `SOUL.md` em [agents/profiles](agents/profiles). Cada perfil tem seu próprio workspace e pode ser chamado em uma subsessão visível.

- `poteto-agent` implementa o escopo e verifica o próprio trabalho.
- `poteto-reviewer` revisa de forma independente, sem editar o projeto. A sessão principal chama uma nova instância quando o playbook exige, o usuário pede ou o risco justifica.
- O coordenador continua sendo a sessão que recebeu o trabalho. Comment Sicko e os outros papéis são briefs, não perfis adicionais.

Para configurar em outro Gateway, primeiro confira `openclaw agents list --json`. Para cada perfil ausente, prepare um workspace dedicado com o `SOUL.md` correspondente e depois execute `openclaw agents add <id> --workspace <caminho-absoluto> --non-interactive`. Acrescente os dois IDs ao `subagents.allowAgents` do agente coordenador, preservando o que ele já pode delegar e incluindo o próprio ID se ele já delegava a si mesmo. Não copie a alma, a memória ou as credenciais do coordenador para os workspaces dos perfis.

## Verificar ou atualizar o port

Execute `python3 scripts/smoke.py` para empacotar o checkout e testar a instalação e a descoberta num perfil temporário. O teste não ativa o plugin no perfil corrente. Para observar supervisão e retomada é necessário um Gateway com sessões visíveis; elas não são simuladas pelo teste.

O commit de importação trouxe as skills, papéis e automações do pstack 0.15.46 ([aaeb0ea](https://github.com/cursor/plugins/commit/aaeb0ea3a0584995aa8f55ce44c6c5259414b896)); a base atual é o [upstream de referência](https://github.com/cursor/plugins/commit/e8c120c934bfba4e95da2644a9fa573181c92bff), pstack 0.15.51. O port não inclui o guia `docs/` nem o manifesto `.cursor-plugin` do upstream. Ao atualizar a base, compare essas áreas e reaplique os contratos de sessão, integrações e descoberta — não substitua o diretório de skills às cegas. O material adaptado conserva a [licença MIT de Lauren Tan](LICENSE).
