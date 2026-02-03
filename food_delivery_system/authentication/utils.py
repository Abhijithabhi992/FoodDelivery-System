from twilio.rest import Client
from django.conf import settings


def send_otp(phone, otp):
    client = Client(
        settings.TWILIO_ACCOUNT_SID,
        settings.TWILIO_AUTH_TOKEN
    )

    message = client.messages.create(
        body=f"Your Whizz OTP is {otp}. Do not share it.",
        from_=settings.TWILIO_PHONE_NUMBER,  
        to=f"+91{phone}"                  
    )

    return message.sid
