"""Converte um CSV fictício em notificações HTML locais."""
import argparse
import csv
from datetime import date
from html import escape
from pathlib import Path

FIELDS = ("nota", "responsavel", "vencimento", "situacao", "fornecedor")


def processar(origem, referencia):
    grupos, excecoes, registros = {}, [], {}
    with origem.open(encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, strict=True)
        if leitor.fieldnames != list(FIELDS):
            raise ValueError("Cabeçalho inválido. Use: " + ",".join(FIELDS))
        for linha in leitor:
            valores = [linha.get(campo) for campo in FIELDS]
            if None in linha or not all(valor and valor.strip() for valor in valores):
                excecoes.append((leitor.line_num, "campos ausentes ou excedentes"))
                continue
            nota, responsavel, prazo, situacao, fornecedor = (valor.strip() for valor in valores)
            try:
                vencimento = date.fromisoformat(prazo)
                if vencimento.isoformat() != prazo:
                    raise ValueError
            except ValueError:
                excecoes.append((leitor.line_num, "vencimento inválido"))
                continue
            if situacao not in {"aberta", "regularizada"}:
                excecoes.append((leitor.line_num, "situação inválida"))
                continue
            registros.setdefault(nota, {}).setdefault(
                (responsavel, vencimento, situacao, fornecedor), leitor.line_num
            )
    for nota, variantes in sorted(registros.items()):
        if len(variantes) > 1:
            excecoes.extend((linha, "nota com dados conflitantes") for linha in variantes.values())
            continue
        responsavel, vencimento, situacao, fornecedor = next(iter(variantes))
        if situacao == "aberta" and vencimento < referencia:
            grupos.setdefault(responsavel, []).append((nota, vencimento, fornecedor))
    return grupos, sorted(excecoes)


def renderizar(responsavel, pendencias, referencia):
    linhas = "".join(
        f"<tr><td>{escape(nota)}</td><td>{escape(fornecedor)}</td><td>{prazo:%d/%m/%Y}</td>"
        f"<td>{(referencia - prazo).days}</td></tr>" for nota, prazo, fornecedor in pendencias
    )
    return f"""<!doctype html>
<html lang="pt-BR"><meta charset="utf-8"><title>Pendências de notas fiscais</title>
<style>
body{{margin:0;background:#eef2f6;color:#182b3a;font:17px system-ui,sans-serif}}
main{{max-width:690px;margin:40px auto;padding:34px 40px;background:white;border-top:5px solid #176963;border-radius:12px}}
h1{{font-size:32px;margin:10px 0}} small{{color:#466070}} table{{border-collapse:collapse;width:100%;margin:24px 0}}
th,td{{padding:12px;text-align:left;border-bottom:1px solid #d9e4ea}} th{{background:#e5f0ef}}
footer{{color:#466070;font-size:14px}}
</style>
<main><small>DEMONSTRAÇÃO · DADOS FICTÍCIOS</small>
<h1>Pendências de notas fiscais</h1><p>Olá, {escape(responsavel)}.</p>
<p>Em {referencia:%d/%m/%Y}, há <strong>{len(pendencias)}</strong> pendência(s) de postagem com prazo vencido.</p>
<table><thead><tr><th>Nota fiscal</th><th>Fornecedor</th><th>Vencimento</th><th>Dias em atraso</th></tr></thead>
<tbody>{linhas}</tbody></table>
<p>Confira os documentos listados e priorize a regularização dos prazos mais antigos.</p><footer>Prévia gerada localmente para o portfólio.</footer></main></html>
"""


def gerar(origem, destino, referencia):
    grupos, excecoes = processar(origem, referencia)
    destino.mkdir(parents=True, exist_ok=False)
    for indice, (responsavel, notas) in enumerate(sorted(grupos.items()), 1):
        (destino / f"notificacao-{indice:02}.html").write_text(
            renderizar(responsavel, notas, referencia), encoding="utf-8"
        )
    return len(grupos), excecoes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("saida", type=Path, help="diretório novo para as prévias")
    parser.add_argument("--referencia", required=True, type=date.fromisoformat)
    args = parser.parse_args()
    try:
        total, excecoes = gerar(args.csv, args.saida, args.referencia)
    except (OSError, ValueError, csv.Error) as erro:
        parser.exit(1, f"Erro: {erro}\n")
    print(f"{total} prévia(s), {len(excecoes)} exceção(ões).")
    for linha, motivo in excecoes:
        print(f"Linha {linha}: {motivo}")


if __name__ == "__main__":
    main()
