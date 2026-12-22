"""
Django settings for the Freya Publishing project.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def _env(key, default=''):
    return os.environ.get(key, default)


def _env_bool(key, default=False):
    return os.environ.get(key, str(default)).lower() in ('1', 'true', 'yes', 'on')


def _env_list(key, default=''):
    raw = os.environ.get(key, default)
    return [x.strip() for x in raw.split(',') if x.strip()]


SECRET_KEY = _env('DJANGO_SECRET_KEY', 'django-insecure-_9bvvgfpli*h#^w710y&o8s-^))g2s_^#bgv)2wi!29h9lr7d3')
DEBUG = _env_bool('DJANGO_DEBUG', True)
ALLOWED_HOSTS = _env_list('DJANGO_ALLOWED_HOSTS', 'localhost,127.0.0.1,testserver')


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'publishing',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'freya.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'publishing.context_processors.brand',
            ],
        },
    },
]

WSGI_APPLICATION = 'freya.wsgi.application'

ADMINS = [
    (_env('ADMIN_NAME', 'Editor'), _env('ADMIN_EMAIL', 'editor@example.com')),
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'static_collected'

# File-based cache for contact form rate limiting
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.filebased.FileBasedCache',
        'LOCATION': _env('CACHE_DIR', str(BASE_DIR / 'cache')),
    }
}

CONTACT_RATE_LIMIT = int(_env('CONTACT_RATE_LIMIT', '3'))
CONTACT_RATE_WINDOW = int(_env('CONTACT_RATE_WINDOW', '3600'))

# Brand (override via env on the server)
BRAND = {
    'NAME':         _env('FREYA_NAME',         'Freya Publishing'),
    'SHORT':        _env('FREYA_SHORT',        'Freya'),
    'TAGLINE':      _env('FREYA_TAGLINE',      'Stories worth telling.'),
    'EMAIL':        _env('FREYA_EMAIL',        'editor@example.com'),
    'SUBMISSIONS':  _env('FREYA_SUBMISSIONS',  'submissions@example.com'),
}

# Email (override via env on the server for production SMTP)
EMAIL_BACKEND = _env('EMAIL_BACKEND', 'django.core.mail.backends.console.EmailBackend')
EMAIL_HOST = _env('EMAIL_HOST', '')
EMAIL_PORT = int(_env('EMAIL_PORT', '25'))
EMAIL_HOST_USER = _env('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = _env('EMAIL_HOST_PASSWORD', '')
EMAIL_USE_TLS = _env_bool('EMAIL_USE_TLS', False)
DEFAULT_FROM_EMAIL = _env('DEFAULT_FROM_EMAIL', _env('ADMIN_EMAIL', 'freya@localhost'))

# Production-only hardening
if not DEBUG:
    SECURE_SSL_REDIRECT = _env_bool('SECURE_SSL_REDIRECT', True)
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_HSTS_SECONDS = int(_env('SECURE_HSTS_SECONDS', '31536000'))
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_REFERRER_POLICY = 'same-origin'
    X_FRAME_OPTIONS = 'DENY'
    CSRF_TRUSTED_ORIGINS = [
        f'https://{h}' for h in ALLOWED_HOSTS
        if h not in ('localhost', '127.0.0.1', 'testserver')
    ]
