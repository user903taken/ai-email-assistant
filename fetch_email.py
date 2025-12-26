import imapclient
import email
import ssl
from utils import decode_text, extract_body

IMAP_SERVER = "imap.gmail.com"


def get_unread_emails(email_user, app_password):
    try:
        # 🔥 FIX: disable SSL verification
        ssl_context = ssl._create_unverified_context()

        imap = imapclient.IMAPClient(
            IMAP_SERVER,
            ssl=True,
            ssl_context=ssl_context
        )

        imap.login(email_user, app_password)
        imap.select_folder('INBOX')

        messages = imap.search(['UNSEEN'])
        result = []

        for msg_id in messages:
            raw = imap.fetch([msg_id], ['RFC822'])[msg_id][b'RFC822']
            msg = email.message_from_bytes(raw)

            subject = decode_text(msg.get('Subject'))
            sender = decode_text(msg.get('From'))
            body = extract_body(msg)

            result.append({
                'id': msg_id,
                'from': sender,
                'subject': subject,
                'body': body
            })

        imap.logout()
        return result

    except Exception as e:
        print("Error fetching email:", e)
        return []
