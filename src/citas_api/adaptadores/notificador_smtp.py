"""Adaptador del puerto Notificador: envía el SMS como correo a la pasarela."""

import smtplib
from email.message import EmailMessage


class NotificadorSMTP:
    def __init__(self, host: str, port: int) -> None:
        self.host = host
        self.port = port

    def enviar(self, telefono: str, asunto: str, texto: str) -> None:
        msg = EmailMessage()
        msg["From"] = "avisos@reservasalud.test"
        msg["To"] = telefono.lstrip("+") + "@sms.reservasalud.test"
        msg["Subject"] = asunto
        msg.set_content(texto)
        with smtplib.SMTP(self.host, self.port, timeout=10) as smtp:
            smtp.send_message(msg)
