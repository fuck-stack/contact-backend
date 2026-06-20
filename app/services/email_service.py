import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings
from app.core.logging import logger

class EmailService:
    def _send_email(self, to: str, subject: str, body: str):
        try:
            msg = MIMEMultipart()
            msg["From"] = settings.SMTP_USER
            msg["To"] = to
            msg["Subject"] = subject
            msg.attach(MIMEText(body, "plain", "utf-8"))

            with smtplib.SMTP_SSL(settings.SMTP_HOST, settings.SMTP_PORT) as server:
                server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
                server.send_message(msg)
            logger.info(f"Email sent to {to}")
        except Exception as e:
            logger.error(f"Failed to send email to {to}: {e}")
            raise  # чтобы выше обработать

    def send_owner_email(self, data, sentiment, reply):
        subject = f"Новое обращение от {data.name}"
        body = f"""
Имя: {data.name}
Телефон: {data.phone}
Email: {data.email}
Комментарий: {data.comment}

Анализ тональности: {sentiment.get('sentiment', 'unknown')} (оценка: {sentiment.get('score', 0)})
Сгенерированный ответ: {reply}
        """
        self._send_email(settings.OWNER_EMAIL, subject, body)

    def send_user_email(self, data, reply):
        subject = "Мы получили ваше обращение"
        body = f"""
Здравствуйте, {data.name}!

Спасибо за ваше обращение. Мы свяжемся с вами в ближайшее время.

Наш предварительный ответ:
{reply}

С уважением,
Команда поддержки
        """
        self._send_email(data.email, subject, body)