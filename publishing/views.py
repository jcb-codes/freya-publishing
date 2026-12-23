from django.conf import settings
from django.core.cache import cache
from django.core.mail import mail_admins
from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import ContactForm


def _ctx(request):
    return {'brand': settings.BRAND}


def home(request):
    return render(request, 'home.html', _ctx(request))


def services(request):
    return render(request, 'services.html', _ctx(request))


def authors(request):
    return render(request, 'authors.html', _ctx(request))


def events(request):
    return render(request, 'events.html', _ctx(request))


def contact(request):
    ctx = _ctx(request)
    if request.method == 'POST':
        form = ContactForm(request.POST)

        limit = getattr(settings, 'CONTACT_RATE_LIMIT', 3)
        window = getattr(settings, 'CONTACT_RATE_WINDOW', 3600)
        ip = _client_ip(request)
        cache_key = f'contact-rl:{ip}'
        attempts = cache.get(cache_key, 0)
        if attempts >= limit:
            messages.error(request, 'Too many messages from this address. Please try again later.')
            return render(request, 'contact.html', {**ctx, 'form': form})

        if form.is_valid():
            if form.cleaned_data.get('website'):
                messages.success(request, 'Thanks — your message has been sent.')
                cache.set(cache_key, attempts + 1, window)
                return redirect('contact')

            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            body = form.cleaned_data['message']
            message = (
                f"New contact form submission\n\n"
                f"Name: {name}\n"
                f"Email: {email}\n"
                f"Subject: {subject}\n\n"
                f"Message:\n{body}"
            )
            mail_admins(subject or 'New contact message', message, fail_silently=True)
            cache.set(cache_key, attempts + 1, window)
            messages.success(request, 'Thanks — your message has been sent.')
            return redirect('contact')
    else:
        form = ContactForm()
    ctx['form'] = form
    return render(request, 'contact.html', ctx)


def _client_ip(request):
    xff = request.META.get('HTTP_X_FORWARDED_FOR')
    if xff:
        return xff.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR', 'unknown')
