from twilio.rest import Client

from app.core.config import settings


class TwilioService:

    def __init__(self):

        self.client = Client(
            settings.TWILIO_ACCOUNT_SID,
            settings.TWILIO_AUTH_TOKEN,
        )

    def send_message(
        self,
        to_number: str,
        message: str,
    ):

        response = self.client.messages.create(
            from_=f"whatsapp:{settings.TWILIO_WHATSAPP_NUMBER}",
            body=message,
            to=f"whatsapp:{to_number}",
        )

        return response.sid