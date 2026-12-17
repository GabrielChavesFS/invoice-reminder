import unittest
from pathlib import Path

import evidencia_email as e


class EvidenciaTest(unittest.TestCase):
    def test_conteudo_calculado_e_artefato_coincidente(self):
        pagina = e.gerar()
        html = Path(__file__).resolve().parents[1] / "exemplos" / "notificacao.html"
        self.assertEqual(html.read_text(encoding="utf-8"), pagina)
        itens = e.registros()
        self.assertEqual(len({r[0] for r in itens}), len(itens))
        self.assertIn(f"Postado ({len(itens)})", pagina)
        self.assertEqual(pagina.count("<tr>"), 21)
        self.assertIn(str(itens[19][0]), pagina)
        self.assertNotIn(str(itens[20][0]), pagina)
