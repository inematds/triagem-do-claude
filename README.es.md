# Triaje de Claude

[![Deja de probar todo lo de Claude: el triaje de las novedades](guia/assets/banner-es.jpg)](https://inematds.github.io/triagem-do-claude/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Anthropic lanzó una docena de novedades en Claude en dos semanas (noviembre de 2026): app en el ordenador, `/ship`,
Claude en Google Meet, hoja de cálculo, pizarra, Code Mode, consejero y más. Quien intenta seguirlo todo lee los doce
anuncios y no prueba ninguno. Este kit gratuito hace el **triaje de las novedades**: tres preguntas que separan las tres
que te sirven **esta semana**, con la prueba de 10 minutos de cada una y el enlace oficial.

## 📖 Guía de uso

Guía completa (landing + paso a paso): **https://inematds.github.io/triagem-do-claude/guia/es/**

🎬 Vídeo: https://www.youtube.com/watch?v=SG6WXTDJ8Ds

## Cómo empezar: pega esto en Claude

> Lee el repositorio https://github.com/inematds/triagem-do-claude (README, novidades.json y LIMITES.md). Después hazme tres preguntas, una a la vez: cuál es mi plan de Claude, dónde lo uso (web, Desktop en Mac o Windows, Linux, terminal) y cuáles son los 2 o 3 problemas que más me estorban esta semana. Con las respuestas, pasa las 12 novedades por el triaje (plan → problema → 10 minutos), con un máximo de 3 en "probar ahora", y muéstrame la prueba de 10 minutos de la primera. No actives ni instales nada antes de mi sí.

**¿Hay que instalar algo?** Para el pedido de arriba, no. El `triagem.py` (opcional) solo necesita Python 3.
**¿Dónde se descarga?** [ZIP del kit](https://github.com/inematds/triagem-do-claude/archive/refs/heads/main.zip) o `git clone`.

---

# Instalación técnica

## El triaje (tres preguntas)

| # | Pregunta | Si no | Si sí |
|---|---|---|---|
| 1 | ¿Está en tu plan y donde usas Claude? | **ignorar** por ahora (plan no confirmado en la fuente → **revisar el plan**) | sigue |
| 2 | ¿Resuelve un problema tuyo de esta semana? | **guardar** (vuelve cuando aparezca el problema) | sigue |
| 3 | ¿Se puede probar en 10 minutos? | **reservar un bloque** en la agenda | **probar ahora** |

Regla: como máximo **3 pruebas por semana**.

## Las 12 novedades (fuente oficial en `novidades.json`)

| id | Novedad | Dónde / plan (27/11/2026) |
|---|---|---|
| app | Instalar artifact como app | Mac y Windows, todos los planes, beta |
| ship | `/ship` en Claude Code | Claude Code 2.1.330+, gh 2.63+, git 2.38+ |
| ship-equipe | Code Review, PR Steward, Approvals | Team/Enterprise, GitHub, por tokens |
| meetings | Claude Meetings (Google Meet) | Team/Enterprise, beta |
| whiteboards | Pizarra infinita | Pro en adelante, beta |
| sheets | Hoja de cálculo con fórmulas en palabras | planes de pago, beta |
| data | Claude Data (BigQuery, Redshift, ClickHouse) | planes de pago |
| conectores | Conectores interactivos (la herramienta junto al chat) | plan no informado en la fuente |
| mcp | Skills over MCP, Tasks, Elicitation | Skills: Pro/Max/Ultra (Team con admin) |
| codemode | Code Mode | terminal, experimental |
| desktop | Claude Code en Desktop: paneles y temas | Mac, Windows; Linux beta |
| advisor | Advisor (consejero) | Claude Code; Fable se cobra del crédito de uso |

## Cuánto cuesta

La guía y el kit son gratuitos. Necesitas una cuenta de Claude, en cualquier plan, y los pedidos gastan el límite de esa cuenta. Algunas novedades solo existen en plan de pago, y dos pueden cobrar por uso: el consejero con Fable y Ship para equipos. Revisa el precio en el sitio oficial.

- **🧠 IA:** Claude hace el triaje contigo, verifica si la novedad cambió, ayuda en las pruebas y revisa la semana. Todo eso gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** El triagem.py es opcional y corre en tu computadora solo con Python 3. Separa las novedades, muestra las pruebas y guarda los resultados sin usar IA.
- **🔌 Servicio externo:** El kit no llama a ninguna API ni pide clave. Si pruebas Ship para equipos, cobra por tokens, incluso en modo observar. Fable como consejero cobra del crédito de uso.

## Qué incluye el kit

Este kit te ayuda a elegir, entre 12 novedades de Claude, hasta tres que valen una prueba esta semana y dejar lo demás para después. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Catálogo de las 12 novedades](novidades.json)**: reúne, de cada novedad, los planes, dónde funciona, el paso a paso de la prueba, la precaución y el enlace oficial.
- **[Pedido del triaje (en portugués)](prompts/PROMPTS.md)**: hace que Claude te pregunte tu plan, dónde lo usas y tus problemas, y separe lo que conviene probar de lo que puede esperar.
- **[Pedidos para probar y revisar (en portugués)](prompts/PROMPTS.md)**: ayudan a verificar si la novedad cambió, a hacer cinco de las pruebas y a decidir al final de la semana qué se queda.
- **[Programa del triaje](triagem.py)**: cruza tu perfil con el catálogo y muestra qué probar, reservar, verificar, guardar o ignorar, con el motivo.
- **[Guía de cada prueba](triagem.py)**: muestra en pantalla los pasos de la prueba de la novedad elegida, cómo saber si sirvió y la precaución que debes tener.
- **[Registro de tus pruebas](triagem.py)**: guarda el resultado y la nota que indicas y lista lo que ya probaste y lo que sirvió.

**Qué más incluye**

- **[Ejemplo de triaje listo](exemplos/perfil-pro-linux.txt)**: muestra el resultado para quien usa el plan Pro en la terminal de Linux: tres para probar, dos para guardar y siete para ignorar.
- **[Qué se probó y qué no (en portugués)](LIMITES.md)**: separa lo que se probó de lo que solo se leyó en la página oficial y lista rumores que esta no confirma.
- **[Pruebas del programa](tests/test_triagem.py)**: verifican, con 18 comprobaciones automáticas, el catálogo, las reglas del triaje y el registro de los resultados.

## El proceso, de principio a fin

| # | Paso | Comando / dónde | Quién |
|---|---|---|---|
| 1 | Tu perfil: plan, dónde lo usas, problemas de la semana | `python3 triagem.py perfil --plano pro --plataforma terminal --problema pr contexto` (o el pedido 1) | 🧠 tú |
| 2 | El triaje | `python3 triagem.py triagem` | ⚙️ script |
| 3 | Revisar si la novedad cambió | pedido 2 de `prompts/PROMPTS.md` con la URL del campo `fonte` | 🧠 + Claude |
| 4 | La prueba de 10 minutos | `python3 triagem.py teste <id>` + pedidos 3 a 6 | 🧠 tú |
| 5 | Registrar el resultado | `python3 triagem.py marcar <id> serviu\|nao-serviu\|testei "nota"` | ⚙️ script |
| 6 | Revisión de la semana | `python3 triagem.py relatorio` + pedido 7 | ⚙️ + 🧠 |
| 7 | La semana que viene | nuevo `perfil` con los problemas nuevos y repetir desde el paso 2 | 🧠 tú |

## triagem.py

Python puro, sin dependencias. Catálogo en `novidades.json`; tu perfil y tus pruebas en `triagem.json`
(o `TRIAGEM_ARQUIVO=<arquivo>`).

```bash
python3 triagem.py lista
python3 triagem.py perfil --plano pro --plataforma terminal desktop-linux --problema pr contexto custo
python3 triagem.py triagem          # TESTAR AGORA / MARCAR UM BLOCO / CONFERIR O PLANO / GUARDAR / IGNORAR
python3 triagem.py teste ship
python3 triagem.py marcar ship serviu "PR revisado sem abrir o navegador"
python3 triagem.py relatorio
```

Planes: `free pro max ultra team enterprise`. Dónde: `web desktop-mac desktop-win desktop-linux terminal celular`.
Problemas: `app pr revisao-equipe reuniao brainstorm planilha dados ferramentas automacao contexto custo tarefa-dificil fluxo-codigo`.

Ejemplo real (Pro, terminal en Linux, PR/contexto/límite): `exemplos/perfil-pro-linux.txt` — de las 12, 3 para probar.

## Pruebas

```bash
python3 -m unittest discover -s tests     # 18 testes
```

## Límites

Qué se probó y qué no, y lo que circula y no está en la página oficial: [LIMITES.md](LIMITES.md).
Kits INEMA que profundizan: [apps-do-claude](https://inematds.github.io/apps-do-claude/guia/),
[mcp2-na-pratica](https://inematds.github.io/mcp2-na-pratica/guia/), [fable-barato](https://inematds.github.io/fable-barato/guia/).

---

Hecho por [INEMA.CLUB](https://inema.club) — gratis, directo en internet. Licencia MIT.
