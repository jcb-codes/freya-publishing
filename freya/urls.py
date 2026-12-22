from django.contrib import admin
from django.urls import path
import os

from publishing import views

ADMIN_URL = os.environ.get('DJANGO_ADMIN_URL', 'staff-control/')

urlpatterns = [
    path(f'{ADMIN_URL}/', admin.site.urls),
    path('', views.home, name='home'),
    path('services/', views.services, name='services'),
    path('authors/', views.authors, name='authors'),
    path('events/', views.events, name='events'),
    path('contact/', views.contact, name='contact'),
]
