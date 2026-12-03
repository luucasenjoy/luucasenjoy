"""Gera arquivos .eml e um relatório a partir da carteira fictícia."""
import csv
from email.message import EmailMessage
from email.policy import SMTP
from pathlib import Path

BASE = Path(__file__).resolve().parent


def gerar():
    destino = BASE / "rascunhos"
    destino.mkdir(exist_ok=True)
    grupos = {}
    with (BASE / "carteira.csv").open(encoding="utf-8", newline="") as arquivo:
        for linha in csv.DictReader(arquivo):
            grupos.setdefault((linha["empresa"], linha["email"]), []).append(linha)
    with (destino / "resultado.csv").open("w", newline="", encoding="utf-8") as arquivo:
        log = csv.writer(arquivo)
        log.writerow(["empresa", "arquivos", "resultado"])
        for (empresa, email), itens in grupos.items():
            documentos = [BASE / "documentos" / (item["apolice"] + ".pdf") for item in itens]
            saida = destino / (empresa + ".eml")
            faltantes = [p.name for p in documentos if not p.is_file()]
            if faltantes:
                saida.unlink(missing_ok=True)
                log.writerow([empresa, ", ".join(faltantes), "pendência de documento"])
                continue
            msg = EmailMessage(policy=SMTP)
            msg["From"] = "demonstracao@example.org"
            msg["To"] = email
            msg["Subject"] = "Documentos de demonstração | " + empresa
            msg["X-Unsent"] = "1"
            msg.set_content("Seguem os documentos fictícios para conferência.")
            for documento in documentos:
                msg.add_attachment(documento.read_bytes(), maintype="application",
                                   subtype="pdf", filename=documento.name)
            saida.write_bytes(msg.as_bytes())
            log.writerow([empresa, ", ".join(p.name for p in documentos), "rascunho gerado"])


if __name__ == "__main__":
    gerar()
