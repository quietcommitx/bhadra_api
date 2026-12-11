from django.dispatch import receiver
from django.db.models.signals import post_save
from .models import Order
from django.core.mail import send_mail
from django.core.mail import EmailMessage

@receiver(post_save, sender=Order)
def notify_when_order(sender, instance, created, **kwargs):
   if created:
      print("New order has been placed")
      # send_mail(
      #    "New Order Placed",
      #    f"New order has been placed with total price: {instance.total_price}",
      #    "rms@gmail.com",
      #    ["admin@gmail.com"]
      # )
      

      message = EmailMessage(
         subject="You are awesome!",
         body="Congrats for sending test email with Mailtrap!",
         from_email="hello@demomailtrap.com",
         to=["shtdia0@gmail.com"],
         reply_to=["support@example.com"],
      )
      message.esp_extra = {
         "category": "Integration Test",
         "custom_variables": {"test_variable": "abc"},
      }
      message.send()