from django.shortcuts import render
from django.core.mail import send_mail
from .forms import EmailForm
from django.conf import settings

def send_email_view(request):
    message_sent = False

    if request.method == 'POST':
        form = EmailForm(request.POST)
        if form.is_valid():
            to = form.cleaned_data['to_email']  # FIXED
            subject = form.cleaned_data['subject']
            message = form.cleaned_data['message']

            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [to],
                fail_silently=False
            )

            message_sent = True
    else:
        form = EmailForm()

    return render(request, 'mailapp/send_email.html', {
        'form': form,
        'message_sent': message_sent
    })
