# Triagem do Claude

[![Pare de testar tudo do Claude: a triagem das novidades](guia/assets/banner.jpg)](https://inematds.github.io/triagem-do-claude/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

A Anthropic soltou uma dúzia de novidades no Claude em duas semanas (novembro de 2026): app no computador, `/ship`,
Claude no Google Meet, planilha, quadro branco, Code Mode, conselheiro e mais. Quem tenta acompanhar tudo lê os doze
anúncios e não testa nenhum. Este kit gratuito faz a **triagem das novidades**: três perguntas que separam as três
que valem para você **esta semana**, com o teste de 10 minutos de cada uma e o link oficial.

## 📖 Guia de uso

Guia completo (landing + passo a passo): **https://inematds.github.io/triagem-do-claude/guia/**

🎬 Vídeo: https://www.youtube.com/watch?v=SG6WXTDJ8Ds

## Como começar: cole isto no Claude

> Leia o repositório https://github.com/inematds/triagem-do-claude (README, novidades.json e LIMITES.md). Depois me faça três perguntas, uma de cada vez: qual é o meu plano do Claude, onde eu uso (web, Desktop no Mac ou Windows, Linux, terminal) e quais são os 2 ou 3 problemas que mais me atrapalham esta semana. Com as respostas, passe as 12 novidades pela triagem (plano → problema → 10 minutos), no máximo 3 em "testar agora", e me mostre o teste de 10 minutos da primeira. Não ligue nem instale nada antes do meu sim.

**Precisa instalar algo?** Para o pedido acima, não. O `triagem.py` (opcional) precisa só de Python 3.
**Onde baixar?** [ZIP do kit](https://github.com/inematds/triagem-do-claude/archive/refs/heads/main.zip) ou `git clone`.

---

# Instalação técnica

## A triagem (três perguntas)

| # | Pergunta | Se não | Se sim |
|---|---|---|---|
| 1 | Está no seu plano e onde você usa o Claude? | **ignorar** por enquanto (plano não confirmado na fonte → **conferir o plano**) | segue |
| 2 | Resolve um problema seu desta semana? | **guardar** (volta quando o problema aparecer) | segue |
| 3 | Dá para testar em 10 minutos? | **marcar um bloco** na agenda | **testar agora** |

Regra: no máximo **3 testes por semana**.

## As 12 novidades (fonte oficial em `novidades.json`)

| id | Novidade | Onde / plano (27/11/2026) |
|---|---|---|
| app | Instalar artifact como app | Mac e Windows, todos os planos, beta |
| ship | `/ship` no Claude Code | Claude Code 2.1.330+, gh 2.63+, git 2.38+ |
| ship-equipe | Code Review, PR Steward, Approvals | Team/Enterprise, GitHub, por tokens |
| meetings | Claude Meetings (Google Meet) | Team/Enterprise, beta |
| whiteboards | Quadro branco infinito | Pro em diante, beta |
| sheets | Planilha com fórmula em palavras | planos pagos, beta |
| data | Claude Data (BigQuery, Redshift, ClickHouse) | planos pagos |
| conectores | Conectores interativos (a ferramenta ao lado do chat) | plano não informado na fonte |
| mcp | Skills over MCP, Tasks, Elicitation | Skills: Pro/Max/Ultra (Team com admin) |
| codemode | Code Mode | terminal, experimental |
| desktop | Claude Code no Desktop: painéis e temas | Mac, Windows; Linux beta |
| advisor | Advisor (conselheiro) | Claude Code; Fable cobra do crédito de uso |

## O processo, do início ao fim

| # | Passo | Comando / onde | Quem |
|---|---|---|---|
| 1 | Seu perfil: plano, onde usa, problemas da semana | `python3 triagem.py perfil --plano pro --plataforma terminal --problema pr contexto` (ou o pedido 1) | 🧠 você |
| 2 | A triagem | `python3 triagem.py triagem` | ⚙️ script |
| 3 | Conferir se a novidade mudou | pedido 2 de `prompts/PROMPTS.md` com a URL do campo `fonte` | 🧠 + Claude |
| 4 | O teste de 10 minutos | `python3 triagem.py teste <id>` + pedidos 3 a 6 | 🧠 você |
| 5 | Registrar o resultado | `python3 triagem.py marcar <id> serviu\|nao-serviu\|testei "nota"` | ⚙️ script |
| 6 | Revisão da semana | `python3 triagem.py relatorio` + pedido 7 | ⚙️ + 🧠 |
| 7 | Semana que vem | novo `perfil` com os problemas novos e repetir do passo 2 | 🧠 você |

## triagem.py

Python puro, sem dependências. Catálogo em `novidades.json`; seu perfil e seus testes em `triagem.json`
(ou `TRIAGEM_ARQUIVO=<arquivo>`).

```bash
python3 triagem.py lista
python3 triagem.py perfil --plano pro --plataforma terminal desktop-linux --problema pr contexto custo
python3 triagem.py triagem          # TESTAR AGORA / MARCAR UM BLOCO / CONFERIR O PLANO / GUARDAR / IGNORAR
python3 triagem.py teste ship
python3 triagem.py marcar ship serviu "PR revisado sem abrir o navegador"
python3 triagem.py relatorio
```

Planos: `free pro max ultra team enterprise`. Onde: `web desktop-mac desktop-win desktop-linux terminal celular`.
Problemas: `app pr revisao-equipe reuniao brainstorm planilha dados ferramentas automacao contexto custo tarefa-dificil fluxo-codigo`.

Exemplo real (Pro, terminal no Linux, PR/contexto/limite): `exemplos/perfil-pro-linux.txt` — das 12, 3 para testar.

## Testes

```bash
python3 -m unittest discover -s tests     # 18 testes
```

## Limites

O que foi e o que não foi testado, e o que circula e não está na página oficial: [LIMITES.md](LIMITES.md).
Kits INEMA que aprofundam: [apps-do-claude](https://inematds.github.io/apps-do-claude/guia/),
[mcp2-na-pratica](https://inematds.github.io/mcp2-na-pratica/guia/), [fable-barato](https://inematds.github.io/fable-barato/guia/).

---

Feito pelo [INEMA.CLUB](https://inema.club) — grátis, direto na internet. Licença MIT.
