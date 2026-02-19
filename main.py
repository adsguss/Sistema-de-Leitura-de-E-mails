print("MAIN initio")

from email_service import buscar_emails
from parser import extrair_pedido
from excel_service import salvar_excel

def main():
    emails = buscar_emails()

    for email in emails:
        if email.get("assunto") and "Urgente" in email["assunto"]:
            dados = extrair_pedido(email["corpo"])

            if dados:
                salvar_excel(dados)

if __name__ == "__main__":
    main()
