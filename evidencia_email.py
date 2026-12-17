"""Gera evidência HTML local com dados integralmente fictícios."""
from datetime import date, timedelta
from html import escape
from pathlib import Path

STYLE = """
body{margin:0;background:#f4f6f8;color:#222;font:16px Calibri,Arial,sans-serif}
main{max-width:1080px;margin:24px auto;background:#fff;padding:24px;border:1px solid #d9dde3}
h1{font-size:25px;margin:0;background:#0b2e68;color:#fff;padding:14px 18px}
h2{font-size:20px;color:#1f4e78;margin:22px 0 9px}
table{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0 15px}
th,td{border:1px solid #d9dde3;padding:6px 8px;text-align:left}
th{background:#1f4e78;color:white} tr:nth-child(even) td{background:#f4f6f8}
.cards{display:flex;gap:12px;margin:12px 0}.cards div{flex:1;background:#eaf2f8;padding:12px;text-align:center;color:#243447}
.cards strong{display:block;font-size:21px;color:#0b2e68;margin-top:5px}
small,.note{color:#566573}.good{color:#196f3d}.bad{color:#943126}
footer{border-top:2px solid #3478c7;margin-top:22px;padding-top:12px;color:#566573}
"""

def tabela(colunas, linhas):
    cab = "".join(f"<th>{escape(c)}</th>" for c in colunas)
    corpo = "".join(
        "<tr>" + "".join(f"<td>{escape(str(c))}</td>" for c in linha) + "</tr>"
        for linha in linhas
    )
    return f"<table><thead><tr>{cab}</tr></thead><tbody>{corpo}</tbody></table>"

def cards(pares):
    return '<div class="cards">' + "".join(
        f"<div>{escape(t)}<strong>{escape(str(v))}</strong></div>" for t, v in pares
    ) + "</div>"

def pagina(titulo, conteudo, faixa=True):
    cab = f"<h1>{escape(titulo)}</h1>" if faixa else ""
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>{escape(titulo)}</title>
<style>{STYLE}</style></head><body><main>{cab}{conteudo}
<footer><small>Dados fictícios · Exemplo demonstrativo</small><br>
Atenciosamente,<br><strong>Equipe de Operações</strong><br>Administração de Contratos</footer>
</main></body></html>
"""

def data(dia):
    return dia.strftime("%d/%m/%Y")

FORNECEDORES = ("Terraclara Insumos Técnicos Ltda.", "Nascente Sul Montagens Ltda.",
                "Prumo Boreal Ferragens Ltda.", "Via Cedral Suprimentos Ltda.")
PESSOAS = ("Marina Teixeira Fontoura", "Diego Ramos Valença", "Helena Brito Noronha")

def registros():
    corte = date(2027, 4, 21)
    return [
        (674210 + i, 4172, 81245 + i * 13, FORNECEDORES[i % 4],
         ("Compras", "Contrato")[i % 2], PESSOAS[i % 3], data(corte - timedelta(days=8 + i % 15)))
        for i in range(64)
    ]

def gerar():
    itens = registros()
    amostra = itens[:20]
    return pagina("Pendências de Postagem de Notas Fiscais",
        "<p>Prezados,</p><p>Seguem as pendências identificadas na postagem de notas fiscais. "
        "Solicitamos a conferência e a regularização dos registros relacionados.</p>"
        "<p>Na operação, o detalhamento completo das pendências segue em planilha anexa.</p>"
        f"<h2>Postado ({len(itens)})</h2>"
        f"<p class='note'>Exibindo os primeiros {len(amostra)} de {len(itens)} registros.</p>"
        + tabela(("ID","CO","Nº Documento","Fornecedor","Tipo","Funcionário","Data de Criação da Postagem"), amostra)
        + "<p class='note'>Mensagem elaborada com apoio de IA. Em caso de dúvida, procure o suporte de sistemas.</p>",
        faixa=False)

if __name__ == "__main__":
    Path("exemplos/notificacao.html").write_text(gerar(), encoding="utf-8")
