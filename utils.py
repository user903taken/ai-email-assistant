from email.header import decode_header

def decode_text(value):
    if not value:
        return "(No subject)"

    decoded_parts = decode_header(value)
    text, encoding = decoded_parts[0]

    if isinstance(text, bytes):
        return text.decode(encoding or "utf-8", errors="ignore")

    return text


def extract_body(msg):
    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get("Content-Disposition"))

            if content_type == "text/plain" and "attachment" not in content_disposition:
                payload = part.get_payload(decode=True)
                if payload:
                    return payload.decode(errors="ignore")
    else:
        payload = msg.get_payload(decode=True)
        if payload:
            return payload.decode(errors="ignore")

    return ""
