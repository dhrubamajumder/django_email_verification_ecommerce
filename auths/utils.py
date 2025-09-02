from django.contrib.sites.shortcuts import get_current_site
from django.core.mail import EmailMessage
from django.template.loader import render_to_string

def send_verification_email(request, user, profile):
    current_site = get_current_site(request)
    verification_link = f"http://{current_site.domain}/verify/{profile.verification_token}/"

    email_subject = "Verify Your Email"
    email_body = render_to_string(
        "auth/verifi.html",
        {"user": user, "verification_link": verification_link}
    )

    email = EmailMessage(
        subject=email_subject,
        body=email_body,
        to=[user.email]
    )
    email.content_subtype = "html"   
    email.send()
