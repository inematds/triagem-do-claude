"""Testes do triagem.py: python3 -m unittest discover -s tests"""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TRIAGEM = RAIZ / "triagem.py"
CAT = json.loads((RAIZ / "novidades.json").read_text(encoding="utf-8"))


def rodar(pasta, *args):
    env = dict(os.environ, TRIAGEM_ARQUIVO=str(Path(pasta) / "triagem.json"), TRIAGEM_HOJE="2026-11-27")
    r = subprocess.run([sys.executable, str(TRIAGEM), *args], cwd=pasta, env=env, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def vereditos(pasta):
    rc, out = rodar(pasta, "triagem", "--json")
    assert rc == 0, out
    return {l["id"]: l["veredito"] for l in json.loads(out)}


class TestCatalogo(unittest.TestCase):
    def test_doze_novidades_com_campos(self):
        ns = CAT["novidades"]
        self.assertEqual(len(ns), 12)
        campos = {"id", "nome", "oque", "planos", "plataformas", "status", "problemas", "teste_minutos",
                  "teste", "serviu_se", "cuidado", "kit", "fonte"}
        for n in ns:
            self.assertTrue(campos <= set(n), n["id"])
            self.assertTrue(n["fonte"].startswith("https://"), n["id"])
            self.assertEqual(len(n["teste"]), 3, n["id"])
            for p in n["problemas"]:
                self.assertIn(p, CAT["problemas"], n["id"])

    def test_ids_unicos(self):
        ids = [n["id"] for n in CAT["novidades"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_fatos_que_nao_repetimos(self):
        texto = json.dumps(CAT, ensure_ascii=False).lower()
        for errado in ["atlan\"", "fix with claude", "8 horas", "claude.ai/reset", "150.000", "@claude stop"]:
            self.assertNotIn(errado, texto)
        sheets = next(n for n in CAT["novidades"] if n["id"] == "sheets")
        self.assertNotIn("free", sheets["planos"])
        wb = next(n for n in CAT["novidades"] if n["id"] == "whiteboards")
        self.assertNotIn("free", wb["planos"])


class TestPerguntas(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def test_sem_perfil_avisa(self):
        rc, out = rodar(self.d, "triagem")
        self.assertNotEqual(rc, 0)
        self.assertIn("sem perfil", out)

    def test_pergunta1_plano_ignora(self):
        rodar(self.d, "perfil", "--plano", "pro", "--plataforma", "web", "--problema", "reuniao")
        self.assertEqual(vereditos(self.d)["meetings"], "IGNORAR")

    def test_pergunta1_plataforma_ignora(self):
        rodar(self.d, "perfil", "--plano", "max", "--plataforma", "desktop-linux", "--problema", "app")
        self.assertEqual(vereditos(self.d)["app"], "IGNORAR")

    def test_pergunta2_sem_problema_guarda(self):
        rodar(self.d, "perfil", "--plano", "max", "--plataforma", "web", "--problema", "planilha")
        v = vereditos(self.d)
        self.assertEqual(v["whiteboards"], "GUARDAR")
        self.assertEqual(v["sheets"], "TESTAR AGORA")

    def test_pergunta3_teste_longo_marca_bloco(self):
        rodar(self.d, "perfil", "--plano", "team", "--plataforma", "web", "--problema", "dados")
        self.assertEqual(vereditos(self.d)["data"], "MARCAR UM BLOCO")

    def test_no_maximo_tres_por_semana(self):
        rodar(self.d, "perfil", "--plano", "team", "--plataforma", "web", "desktop-mac", "terminal",
              "--problema", *CAT["problemas"].keys())
        v = vereditos(self.d)
        self.assertEqual(sum(1 for x in v.values() if x == "TESTAR AGORA"), 3)

    def test_plano_nao_confirmado_manda_conferir(self):
        # a página oficial não diz os planos dos conectores interativos: não descartar no chute
        rodar(self.d, "perfil", "--plano", "free", "--plataforma", "web", "--problema", "ferramentas")
        self.assertEqual(vereditos(self.d)["conectores"], "CONFERIR O PLANO")

    def test_plano_nao_confirmado_sem_problema_guarda(self):
        rodar(self.d, "perfil", "--plano", "free", "--plataforma", "terminal", "--problema", "planilha")
        self.assertEqual(vereditos(self.d)["codemode"], "GUARDAR")

    def test_plano_confirmado_fora_ignora(self):
        rodar(self.d, "perfil", "--plano", "free", "--plataforma", "web", "--problema", "planilha")
        self.assertEqual(vereditos(self.d)["sheets"], "IGNORAR")

    def test_problema_desconhecido_recusa(self):
        rc, out = rodar(self.d, "perfil", "--plano", "pro", "--plataforma", "web", "--problema", "voar")
        self.assertNotEqual(rc, 0)
        self.assertIn("problema desconhecido", out)

    def test_free_nunca_recebe_testar_agora(self):
        rodar(self.d, "perfil", "--plano", "free", "--plataforma", "terminal", "--problema", "pr")
        v = vereditos(self.d)
        self.assertEqual(v["ship"], "CONFERIR O PLANO")  # plano do Claude Code não confirmado na fonte
        self.assertNotIn("TESTAR AGORA", v.values())


class TestTesteERelatorio(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()

    def test_teste_mostra_passos_e_fonte(self):
        rc, out = rodar(self.d, "teste", "codemode")
        self.assertEqual(rc, 0)
        self.assertIn("CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1", out)
        self.assertIn("Fonte: https://code.claude.com/docs/en/code-mode", out)

    def test_id_desconhecido(self):
        rc, out = rodar(self.d, "teste", "xyz")
        self.assertNotEqual(rc, 0)

    def test_marcar_e_relatorio_usa_ultimo(self):
        rodar(self.d, "marcar", "ship", "testei")
        rodar(self.d, "marcar", "ship", "serviu", "PR revisado sozinho")
        rodar(self.d, "marcar", "codemode", "nao-serviu")
        rc, out = rodar(self.d, "relatorio")
        self.assertIn("Testadas: 2 de 12 · serviram: 1", out)
        self.assertIn("Fica no seu dia a dia: /ship no Claude Code", out)

    def test_relatorio_vazio(self):
        rc, out = rodar(self.d, "relatorio")
        self.assertIn("nenhum teste marcado", out)


if __name__ == "__main__":
    unittest.main()
