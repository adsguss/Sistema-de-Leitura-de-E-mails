import imaplib
import email
from config import EMAIL, PASSWORD, IMAP_SERVER

def buscar_emails():
    mail = imaplib.IMAP4_SSL(IMAP_SERVER)
    mail.login(EMAIL, PASSWORD)

    mail.select("inbox")
    status, mensagens = mail.search(None, '(UNSEEN)')

    email_ids = mensagens[0].split()
    lista_emails = []

    for e_id in email_ids:
        status, dados = mail.fetch(e_id, "(RFC822)")
        raw_email = dados[0][1]

        msg = email.message_from_bytes(raw_email)

        assunto = msg["subject"]

        corpo = ""
        if msg.is_multipart():
            for part in msg.walk():
                if part.get_content_type() == "text/plain":
                    corpo = part.get_payload(decode=True).decode(errors="ignore")
        else:
            corpo = msg.get_payload(decode=True).decode(errors="ignore")

        lista_emails.append({
            "assunto": assunto,
            "corpo": corpo
        })

    mail.logout()
    return lista_emails
