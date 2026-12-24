# Claude Triage

[![Stop testing everything in Claude: triage what's new](guia/assets/banner-en.jpg)](https://inematds.github.io/triagem-do-claude/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Anthropic released a dozen new things in Claude in two weeks (November 2026): desktop app, `/ship`,
Claude in Google Meet, spreadsheet, whiteboard, Code Mode, advisor and more. Anyone trying to keep up with all of it reads all twelve
announcements and tests none. This free kit **triages what's new**: three questions that single out the three
that are worth it for you **this week**, with a 10-minute test for each one and the official link.

## 📖 User guide

Full guide (landing + step by step): **https://inematds.github.io/triagem-do-claude/guia/en/**

🎬 Vídeo: https://www.youtube.com/watch?v=SG6WXTDJ8Ds

## Getting started: paste this into Claude

> Read the repository https://github.com/inematds/triagem-do-claude (README, novidades.json and LIMITES.md). Then ask me three questions, one at a time: what my Claude plan is, where I use it (web, Desktop on Mac or Windows, Linux, terminal) and which 2 or 3 problems are bothering me the most this week. With my answers, run the 12 new features through the triage (plan → problem → 10 minutes), with at most 3 in "test now", and show me the 10-minute test for the first one. Don't turn on or install anything before I say yes.

**Do you need to install anything?** For the request above, no. `triagem.py` (optional) only needs Python 3.
**Where to download?** [Kit ZIP](https://github.com/inematds/triagem-do-claude/archive/refs/heads/main.zip) or `git clone`.

---

# Technical installation

## The triage (three questions)

| # | Question | If not | If so |
|---|---|---|---|
| 1 | Is it in your plan and where you use Claude? | **ignore** for now (plan not confirmed in the source → **check the plan**) | continue |
| 2 | Does it solve a problem you have this week? | **save it** (come back when the problem shows up) | continue |
| 3 | Can you test it in 10 minutes? | **book a time block** on your calendar | **test now** |

Rule: at most **3 tests per week**.

## The 12 new features (official source in `novidades.json`)

| id | New feature | Where / plan (11/27/2026) |
|---|---|---|
| app | Install an artifact as an app | Mac and Windows, all plans, beta |
| ship | `/ship` in Claude Code | Claude Code 2.1.330+, gh 2.63+, git 2.38+ |
| ship-equipe | Code Review, PR Steward, Approvals | Team/Enterprise, GitHub, billed by tokens |
| meetings | Claude Meetings (Google Meet) | Team/Enterprise, beta |
| whiteboards | Infinite whiteboard | Pro and up, beta |
| sheets | Spreadsheet with formulas in plain words | paid plans, beta |
| data | Claude Data (BigQuery, Redshift, ClickHouse) | paid plans |
| conectores | Interactive connectors (the tool next to the chat) | plan not stated in the source |
| mcp | Skills over MCP, Tasks, Elicitation | Skills: Pro/Max/Ultra (Team with admin) |
| codemode | Code Mode | terminal, experimental |
| desktop | Claude Code on Desktop: panes and themes | Mac, Windows; Linux beta |
| advisor | Advisor | Claude Code; Fable is charged to usage credit |

## How much it costs

The guide and the kit are free. You need a Claude account, on any plan, and your requests use up its limit. Some of the new things only exist on a paid plan, and two can charge for usage: the advisor with Fable and Ship for teams. Check the price on the official site.

- **🧠 AI:** Claude does the triage with you, checks whether the new thing has changed, helps with the tests and reviews the week. All of this uses up your plan's limit.
- **⚙️ Software, no AI:** triagem.py is optional and runs on your computer with just Python 3. It sorts the new things, shows the tests and saves the results without using AI.
- **🔌 External service:** The kit doesn't call an API or ask for a key. If you test Ship for teams, it charges per token, even in observe mode. Fable as the advisor charges against your usage credit.

## What’s in the kit

This kit helps you choose, out of 12 new things in Claude, up to three that are worth testing this week and leave the rest for later. Here’s what you get:

**The main pieces**

- **[Catalog of the 12 new things](novidades.json)**: gathers, for each new thing, the plans, where it works, the step-by-step test, the caution and the official link.
- **[Triage prompt (in Portuguese)](prompts/PROMPTS.md)**: gets Claude to ask about your plan, where you use it and your problems, and to separate what to test from what can wait.
- **[Prompts for testing and reviewing (in Portuguese)](prompts/PROMPTS.md)**: help you check whether a new thing has changed, run five of the tests and decide at the end of the week what stays.
- **[Triage program](triagem.py)**: matches your profile against the catalog and shows what to test, book, check, save or ignore, with the reason.
- **[Script for each test](triagem.py)**: shows on screen the steps for testing the new thing you chose, how to tell if it was useful and the caution to take.
- **[Log of your tests](triagem.py)**: keeps the result and the note you enter and lists what you have already tested and what was useful.

**What comes with it**

- **[Example of a finished triage](exemplos/perfil-pro-linux.txt)**: shows the result for someone on the Pro plan in the Linux terminal: three to test, two to save for later and seven to ignore.
- **[What was and wasn't tested (in Portuguese)](LIMITES.md)**: separates what was tested from what was only read on the official page and lists rumors the page doesn't confirm.
- **[Program tests](tests/test_triagem.py)**: check, with 18 automated checks, the catalog, the triage rules and the log of results.

## The process, from start to finish

| # | Step | Command / where | Who |
|---|---|---|---|
| 1 | Your profile: plan, where you use it, this week's problems | `python3 triagem.py perfil --plano pro --plataforma terminal --problema pr contexto` (or request 1) | 🧠 you |
| 2 | The triage | `python3 triagem.py triagem` | ⚙️ script |
| 3 | Check whether the feature has changed | request 2 in `prompts/PROMPTS.md` with the URL from the `fonte` field | 🧠 + Claude |
| 4 | The 10-minute test | `python3 triagem.py teste <id>` + requests 3 to 6 | 🧠 you |
| 5 | Record the result | `python3 triagem.py marcar <id> serviu\|nao-serviu\|testei "nota"` | ⚙️ script |
| 6 | Weekly review | `python3 triagem.py relatorio` + request 7 | ⚙️ + 🧠 |
| 7 | Next week | new `perfil` with the new problems and repeat from step 2 | 🧠 you |

## triagem.py

Pure Python, no dependencies. Catalog in `novidades.json`; your profile and your tests in `triagem.json`
(or `TRIAGEM_ARQUIVO=<arquivo>`).

```bash
python3 triagem.py lista
python3 triagem.py perfil --plano pro --plataforma terminal desktop-linux --problema pr contexto custo
python3 triagem.py triagem          # TESTAR AGORA / MARCAR UM BLOCO / CONFERIR O PLANO / GUARDAR / IGNORAR
python3 triagem.py teste ship
python3 triagem.py marcar ship serviu "PR revisado sem abrir o navegador"
python3 triagem.py relatorio
```

Plans: `free pro max ultra team enterprise`. Where: `web desktop-mac desktop-win desktop-linux terminal celular`.
Problems: `app pr revisao-equipe reuniao brainstorm planilha dados ferramentas automacao contexto custo tarefa-dificil fluxo-codigo`.

Real example (Pro, terminal on Linux, PR/context/limit): `exemplos/perfil-pro-linux.txt` — out of the 12, 3 to test.

## Tests

```bash
python3 -m unittest discover -s tests     # 18 testes
```

## Limits

What was and was not tested, and what is going around but isn't on the official page: [LIMITES.md](LIMITES.md).
INEMA kits that go deeper: [apps-do-claude](https://inematds.github.io/apps-do-claude/guia/),
[mcp2-na-pratica](https://inematds.github.io/mcp2-na-pratica/guia/), [fable-barato](https://inematds.github.io/fable-barato/guia/).

---

Made by [INEMA.CLUB](https://inema.club) — free, right on the internet. MIT License.
