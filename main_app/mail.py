from django.core.mail import EmailMultiAlternatives
from django.conf import settings
from django.template.loader import render_to_string

def send_email(name, dest, link):
    try:
        # Render the HTML template
        email_body = render_to_string('main_app/email.html', {'name': name, 'link': link})
        
        # Create and send email
        msg = EmailMultiAlternatives(
            subject='EMERGENCY',
            body='This is an emergency alert.',  # Plain text fallback
            from_email=f"TEAM RESCUE <{settings.EMAIL_HOST_USER}>",
            to=[dest]
        )
        msg.attach_alternative(email_body, 'text/html')
        msg.send()
    except Exception as e:
        raise ValueError(f"Failed to send email to {dest}: {str(e)}")