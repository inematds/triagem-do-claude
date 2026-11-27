# Pedidos prontos — triagem das novidades do Claude

Cole no Claude (chat, Desktop ou Claude Code). Troque o que está entre `< >`.

## 1. A triagem feita pelo Claude (comece por aqui)

> Leia o repositório https://github.com/inematds/triagem-do-claude (README, novidades.json e LIMITES.md). Depois me
> faça três perguntas, uma de cada vez: qual é o meu plano do Claude, onde eu uso (web, Desktop no Mac ou Windows,
> Linux, terminal) e quais são os 2 ou 3 problemas que mais me atrapalham esta semana. Com as respostas, passe as
> 12 novidades pela triagem: (1) está no meu plano e onde eu uso? não → ignorar; plano não confirmado na fonte →
> conferir; (2) resolve um problema meu desta semana? não → guardar; (3) testa em 10 minutos? sim → testar agora,
> não → marcar um bloco. No máximo 3 em "testar agora". Me mostre a tabela e o teste de 10 minutos da primeira.
> Não ligue nem instale nada antes do meu sim. Se não conseguir abrir o link, me diga e eu anexo o ZIP do kit.

## 2. Conferir se a novidade mudou (antes de testar)

> Abra a página oficial <URL do campo fonte> e me diga, em 5 linhas: o que mudou em relação a isto: "<campo oque,
> planos e status do novidades.json>". Se mudou plano, plataforma ou status, me diga a linha nova do novidades.json.

## 3. /ship pela primeira vez, sem susto

> Estou num repositório de teste. Antes de eu digitar /ship, confira: claude --version (2.1.330 ou mais novo),
> gh --version (2.63 ou mais novo), gh auth status, git --version (2.38 ou mais novo) e git status (só os arquivos
> que eu quero no PR, nenhum segredo). Me diga o que falta. Não faça commit nem push.

## 4. Code Mode: medir antes de ligar

> Vou medir o Code Mode. Me dê uma tarefa deste repositório que leia muitos arquivos e use várias ferramentas, e o
> passo a passo: rodar sem a variável, olhar /context, sair, rodar com CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1, repetir
> a tarefa e olhar /context de novo. No fim, me ajude a anotar os dois números no triagem.py (marcar codemode).

## 5. Advisor numa tarefa que trava

> Esta tarefa costuma travar: <descreva>. Rode com o conselheiro ligado (/advisor) e me diga, no fim, em que pontos
> você consultou o conselheiro e o que mudou na solução. Lembre: o Fable como conselheiro cobra do crédito de uso.

## 6. Whiteboards ou Sheets: o teste de 10 minutos

> <Whiteboards> Aqui estão 20 ideias soltas: <cole>. Monte um quadro, agrupe por tema e marque as 3 mais rápidas.
> <Sheets> Importe este CSV <anexe, sem dado sensível>, some <coluna> por mês e marque o mês mais fraco. Me mostre a
> fórmula que você usou.

## 7. Revisão da semana

> Rode `python3 triagem.py relatorio` (ou leia o meu triagem.json) e me diga: das que eu testei, quais ficam no meu
> dia a dia, quais eu largo e o que entra na triagem da semana que vem.
