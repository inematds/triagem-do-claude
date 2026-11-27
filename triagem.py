#!/usr/bin/env python3
"""triagem.py — a triagem das novidades do Claude (kit triagem-do-claude, inematds, MIT).

Três perguntas para cada novidade:
  1. Está no seu plano e na sua plataforma?        não → IGNORAR (por enquanto)
     (plano que a fonte oficial não confirma → CONFERIR O PLANO, nunca descarte no chute)
  2. Resolve um problema que você tem esta semana?  não → GUARDAR (volta quando o problema aparecer)
  3. Dá para testar em 10 minutos?                  sim → TESTAR AGORA · não → MARCAR UM BLOCO

No máximo 3 em "TESTAR AGORA" por semana (o resto desce para MARCAR UM BLOCO).
Python puro, sem dependências. Catálogo em novidades.json; seu perfil e seus testes em triagem.json
(ou TRIAGEM_ARQUIVO=<arquivo>).

Uso:
  python3 triagem.py perfil --plano pro --plataforma desktop-mac terminal --problema pr custo
  python3 triagem.py triagem            # a lista com o veredito de cada novidade
  python3 triagem.py teste ship         # o teste de 10 minutos de uma novidade
  python3 triagem.py marcar ship serviu "PR aberto e revisado sozinho"
  python3 triagem.py relatorio          # o que você testou e o que serviu
  python3 triagem.py lista              # o catálogo (ids, planos, problemas)
"""
import argparse
import datetime
import json
import os
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
CATALOGO = Path(os.environ.get("TRIAGEM_CATALOGO", RAIZ / "novidades.json"))
ARQ = Path(os.environ.get("TRIAGEM_ARQUIVO", "triagem.json"))
LIMITE_MINUTOS = 10
MAX_POR_SEMANA = 3

PLANOS = ["free", "pro", "max", "ultra", "team", "enterprise"]
PLATAFORMAS = ["web", "desktop-mac", "desktop-win", "desktop-linux", "terminal", "celular"]
ORDEM = {"TESTAR AGORA": 0, "MARCAR UM BLOCO": 1, "CONFERIR O PLANO": 2, "GUARDAR": 3, "IGNORAR": 4}


def hoje():
    return os.environ.get("TRIAGEM_HOJE") or datetime.date.today().isoformat()


def carregar_catalogo():
    dados = json.loads(CATALOGO.read_text(encoding="utf-8"))
    return dados["novidades"]


def carregar():
    if ARQ.exists():
        return json.loads(ARQ.read_text(encoding="utf-8"))
    return {"perfil": None, "testes": []}


def salvar(d):
    ARQ.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def problemas_validos(cat):
    return sorted({p for n in cat for p in n["problemas"]})


def veredito(n, perfil):
    """Devolve (veredito, motivo) para uma novidade e um perfil."""
    plano_incerto = False
    if perfil["plano"] not in n["planos"]:
        if n.get("planos_confirmado", True):
            return "IGNORAR", f"pergunta 1: não está no plano {perfil['plano']} ({', '.join(n['planos'])})"
        plano_incerto = True  # a página oficial não diz os planos: não dá para descartar
    if not set(perfil["plataformas"]) & set(n["plataformas"]):
        return "IGNORAR", f"pergunta 1: não roda em {', '.join(perfil['plataformas'])} ({', '.join(n['plataformas'])})"
    comuns = set(perfil["problemas"]) & set(n["problemas"])
    if not comuns:
        return "GUARDAR", "pergunta 2: não resolve um problema seu desta semana"
    if plano_incerto:
        return "CONFERIR O PLANO", f"resolve {', '.join(sorted(comuns))}, mas a fonte oficial não confirma o plano {perfil['plano']}"
    if n["teste_minutos"] <= LIMITE_MINUTOS:
        return "TESTAR AGORA", f"resolve {', '.join(sorted(comuns))} e testa em {n['teste_minutos']} min"
    return "MARCAR UM BLOCO", f"resolve {', '.join(sorted(comuns))}, mas o teste leva {n['teste_minutos']} min"


def triar(cat, perfil):
    linhas = []
    for n in cat:
        v, motivo = veredito(n, perfil)
        linhas.append({"id": n["id"], "nome": n["nome"], "veredito": v, "motivo": motivo,
                       "minutos": n["teste_minutos"], "peso": len(set(perfil["problemas"]) & set(n["problemas"]))})
    # mais problemas resolvidos primeiro, depois o teste mais curto
    linhas.sort(key=lambda l: (ORDEM[l["veredito"]], -l["peso"], l["minutos"]))
    agora = [l for l in linhas if l["veredito"] == "TESTAR AGORA"]
    for l in agora[MAX_POR_SEMANA:]:
        l["veredito"] = "MARCAR UM BLOCO"
        l["motivo"] += f" (já tem {MAX_POR_SEMANA} para esta semana)"
    linhas.sort(key=lambda l: (ORDEM[l["veredito"]], -l["peso"], l["minutos"]))
    return linhas


def achar(cat, nid):
    for n in cat:
        if n["id"] == nid:
            return n
    sys.exit(f"novidade desconhecida: {nid} (veja: python3 triagem.py lista)")


def cmd_perfil(a, cat):
    d = carregar()
    validos = problemas_validos(cat)
    ruins = [p for p in a.problema if p not in validos]
    if ruins:
        sys.exit(f"problema desconhecido: {', '.join(ruins)}. Use: {', '.join(validos)}")
    d["perfil"] = {"plano": a.plano, "plataformas": a.plataforma, "problemas": a.problema, "em": hoje()}
    salvar(d)
    print(f"perfil salvo: plano {a.plano} · {', '.join(a.plataforma)} · problemas: {', '.join(a.problema) or '—'}")


def precisa_perfil(d):
    if not d.get("perfil"):
        sys.exit("sem perfil. Rode primeiro: python3 triagem.py perfil --plano <plano> --plataforma <...> --problema <...>")
    return d["perfil"]


def cmd_triagem(a, cat):
    perfil = precisa_perfil(carregar())
    linhas = triar(cat, perfil)
    if a.json:
        print(json.dumps(linhas, ensure_ascii=False, indent=2))
        return
    atual = None
    for l in linhas:
        if l["veredito"] != atual:
            atual = l["veredito"]
            print(f"\n== {atual} ==")
        print(f"  {l['id']:<12} {l['nome']:<38} {l['motivo']}")
    agora = [l["id"] for l in linhas if l["veredito"] == "TESTAR AGORA"]
    print(f"\nEsta semana: {', '.join(agora) if agora else 'nada urgente — guarde e siga trabalhando'}.")
    if agora:
        print(f"Próximo passo: python3 triagem.py teste {agora[0]}")


def cmd_teste(a, cat):
    n = achar(cat, a.id)
    print(f"{n['nome']} — {n['oque']}")
    print(f"Planos: {', '.join(n['planos'])} · onde: {', '.join(n['plataformas'])} · {n['status']}")
    print(f"\nTeste de {n['teste_minutos']} min:")
    for i, p in enumerate(n["teste"], 1):
        print(f"  {i}. {p}")
    print(f"\nServiu se: {n['serviu_se']}")
    print(f"Cuidado: {n['cuidado']}")
    if n.get("kit"):
        print(f"Kit INEMA que aprofunda: {n['kit']}")
    print(f"Fonte: {n['fonte']}")


def cmd_marcar(a, cat):
    achar(cat, a.id)
    d = carregar()
    d["testes"].append({"id": a.id, "resultado": a.resultado, "nota": a.nota or "", "em": hoje()})
    salvar(d)
    print(f"{a.id}: {a.resultado}")


def cmd_relatorio(a, cat):
    d = carregar()
    nomes = {n["id"]: n["nome"] for n in cat}
    if not d["testes"]:
        print("nenhum teste marcado ainda (python3 triagem.py marcar <id> serviu|nao-serviu|testei)")
        return
    ultimo = {}
    for t in d["testes"]:
        ultimo[t["id"]] = t
    serviu = [t for t in ultimo.values() if t["resultado"] == "serviu"]
    print(f"Testadas: {len(ultimo)} de {len(cat)} · serviram: {len(serviu)}")
    for t in ultimo.values():
        print(f"  {t['em']}  {nomes[t['id']]:<38} {t['resultado']:<11} {t['nota']}")
    if serviu:
        print("\nFica no seu dia a dia: " + ", ".join(nomes[t["id"]] for t in serviu))


def cmd_lista(a, cat):
    for n in cat:
        print(f"{n['id']:<12} {n['nome']:<38} planos: {','.join(n['planos']):<36} problemas: {','.join(n['problemas'])}")


def main(argv=None):
    cat = carregar_catalogo()
    p = argparse.ArgumentParser(description="Triagem das novidades do Claude: 3 perguntas por novidade.")
    s = p.add_subparsers(dest="cmd", required=True)
    pp = s.add_parser("perfil", help="seu plano, onde você usa o Claude e os problemas desta semana")
    pp.add_argument("--plano", required=True, choices=PLANOS)
    pp.add_argument("--plataforma", nargs="+", required=True, choices=PLATAFORMAS)
    pp.add_argument("--problema", nargs="*", default=[])
    pt = s.add_parser("triagem", help="o veredito de cada novidade")
    pt.add_argument("--json", action="store_true")
    pe = s.add_parser("teste", help="o teste de 10 minutos de uma novidade")
    pe.add_argument("id")
    pm = s.add_parser("marcar", help="registra o resultado de um teste")
    pm.add_argument("id")
    pm.add_argument("resultado", choices=["testei", "serviu", "nao-serviu"])
    pm.add_argument("nota", nargs="?")
    s.add_parser("relatorio", help="o que você testou e o que serviu")
    s.add_parser("lista", help="o catálogo")
    a = p.parse_args(argv)
    {"perfil": cmd_perfil, "triagem": cmd_triagem, "teste": cmd_teste, "marcar": cmd_marcar,
     "relatorio": cmd_relatorio, "lista": cmd_lista}[a.cmd](a, cat)


if __name__ == "__main__":
    main()
