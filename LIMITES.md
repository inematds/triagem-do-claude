# Limites — o que este kit testou e o que não testou (27/11/2026)

## Testado
- `triagem.py`: 18 testes (`python3 -m unittest discover -s tests`), Python 3, sem dependências.
- Perfil real (plano Pro, terminal no Linux, problemas: PR parado, contexto cheio, limite acabando): das 12, **3 para
  testar agora** (Code Mode, /ship, advisor), 2 para guardar, 7 para ignorar. Saída em `exemplos/perfil-pro-linux.txt`.
- As 12 páginas oficiais do `novidades.json` foram lidas (pesquisa web) e responderam 200 em 27/11/2026; /ship e
  Code Mode conferidos de novo na própria documentação.
- No Claude Code 2.1.332 desta máquina: o comando `/ship`, o `/advisor` e a variável
  `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE` existem.

## NÃO testado aqui
- `/ship` de ponta a ponta (abre PR de verdade: faça no seu repositório de teste).
- Code Mode ligado × desligado: a medição foi bloqueada nesta sessão. O teste de 10 min do kit é para você medir.
- Instalar como app (máquina Linux), Meetings e Ship para equipes (plano Team/Enterprise), Whiteboards, Sheets, Data e
  conectores interativos: só pela documentação oficial.

## Fontes e o que ficou de fora
- Fatos só de páginas oficiais (campo `fonte` de cada novidade), lidas em 27/11/2026. Beta muda: confira antes.
- **Planos não confirmados na fonte** (`planos_confirmado: false`): /ship, Code Mode, advisor, Claude Code no Desktop,
  conectores interativos e MCP. Para esses, a triagem responde "CONFERIR O PLANO" em vez de descartar.
- Coisas que circulam sobre essas novidades e NÃO estão na página oficial (não use): Meetings por 8 horas e resumo por
  e-mail; capacidade do Sheets por data; "Fix with Claude"; Code Mode "150 mil para 2 mil tokens"; reset geral de
  limite até 10/12 (o oficial são resets só de uso do Fable, nas ofertas de lançamento); Steward e Approvals fora de
  beta; Windows e Linux "em breve" no Desktop (Windows já tem; Linux em beta).
