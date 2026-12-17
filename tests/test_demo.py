import tempfile
import unittest
from datetime import date
from pathlib import Path

from cobranca_nf_demo import gerar, processar, renderizar

AMOSTRA = Path(__file__).resolve().parents[1] / "exemplos" / "pendencias.csv"
REFERENCIA = date(2026, 12, 16)


class DemoTest(unittest.TestCase):
    def test_agrupa_filtra_e_deduplica(self):
        grupos, _ = processar(AMOSTRA, REFERENCIA)
        self.assertEqual(
            {pessoa: [nota for nota, _, _ in notas] for pessoa, notas in grupos.items()},
            {"Ana Exemplo": ["NF-DEMO-101", "NF-DEMO-102"], "Bruno Modelo": ["NF-DEMO-103"]},
        )

    def test_isola_data_invalida_e_conflitos(self):
        _, excecoes = processar(AMOSTRA, REFERENCIA)
        self.assertEqual([linha for linha, _ in excecoes], [8, 9, 10])

    def test_escapa_dados_no_html(self):
        html = renderizar("<Ana>", [("<nota>", REFERENCIA, "<fornecedor>")], REFERENCIA)
        self.assertIn("&lt;Ana&gt;", html)
        self.assertIn("&lt;nota&gt;", html)
        self.assertIn("&lt;fornecedor&gt;", html)

    def test_gera_arquivos_repetiveis_em_pastas_novas(self):
        with tempfile.TemporaryDirectory() as pasta:
            primeiro, segundo = Path(pasta) / "a", Path(pasta) / "b"
            self.assertEqual(gerar(AMOSTRA, primeiro, REFERENCIA)[0], 2)
            gerar(AMOSTRA, segundo, REFERENCIA)
            self.assertEqual(
                (primeiro / "notificacao-01.html").read_bytes(),
                (segundo / "notificacao-01.html").read_bytes(),
            )
            with self.assertRaises(FileExistsError):
                gerar(AMOSTRA, primeiro, REFERENCIA)

    def test_rejeita_cabecalho_invalido(self):
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "invalido.csv"
            arquivo.write_text("nota,vencimento\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Cabeçalho"):
                processar(arquivo, REFERENCIA)
