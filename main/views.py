from django.shortcuts import render
from django.views import View
from django.http import HttpRequest, HttpResponse
from datetime import datetime


def home(request: HttpRequest) -> HttpResponse:
    """Render home page with greeting."""
    context = {
        'title': 'Головна',
        'update_date': datetime.now(),
        'description': 'Ласкаво просимо на наш сайт!'
    }
    return render(request, 'main/home.html', context)


def about(request: HttpRequest) -> HttpResponse:
    """Render about page with info."""
    context = {
        'title': 'Про нас',
        'update_date': datetime.now(),
        'history': 'Ми компанія з багаторічним досвідом.'
    }
    return render(request, 'main/about.html', context)


class ContactView(View):
    """Class-based view for contacts."""
    def get(self, request: HttpRequest) -> HttpResponse:
        context = {
            'title': 'Контакти',
            'email': '',  
            'phone': '+380999999999',
            'is_online': True
        }
        return render(request, 'main/contact.html', context)


class ServiceView(View):
    """Class-based view for services."""
    def get(self, request: HttpRequest) -> HttpResponse:
        services = [
            {'name': 'Парсинг даних', 'desc': 'Швидкий збір інформації'},
            {'name': 'Django сайти', 'desc': 'Складні веб-системи'},
            {'name': 'Telegram боти', 'desc': 'Автоматизація бізнесу'},
            {'name': 'Аналітика', 'desc': 'Звіти в pandas'}
        ]
        context = {
            'title': 'Послуги',
            'services': services,
            'html_alert': '<b>Акція!</b> Кожна 5-та послуга безкоштовна.',
            'update_date': datetime.now()
        }
        return render(request, 'main/services.html', context)