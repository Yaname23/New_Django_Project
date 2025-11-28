
import pandas as pd
from datetime import datetime, timezone, timedelta

from django.http import HttpResponse, HttpRequest

from .models import Order, Client, Product


def shop_index(request):
    context = {

    }
    return render(request, 'shopapp/base.html', context=context)


def home_page(request):
    context = {

    }
    return render(request, 'shopapp/home.html', context=context)


def about_me(request):
    context = {

    }
    return render(request, 'shopapp/about-me.html', context=context)


def info_list(request, client_id=None, products=None):
    orders = Order.objects.select_related('client').prefetch_related('products').all()

    now = datetime.now()

    # фильтры по датам
    last_week = now - timedelta(days=7)
    last_month = now - timedelta(days=30)
    last_year = now - timedelta(days=365)

    orders_week = Order.objects.filter(created_at__gte=last_week).order_by('client__name', 'created_at')
    orders_month = Order.objects.filter(created_at__gte=last_month).order_by('client__name', 'created_at')
    orders_year = Order.objects.filter(created_at__gte=last_year).order_by('client__name', 'created_at')

    context = {

        "orders": orders,
        "now": now,

        "orders_week": orders_week,
        "orders_month": orders_month,
        "orders_year": orders_year,

    }

    return render(request, 'shopapp/info_list.html', context=context)


def orders_list(request: HttpRequest):
    yesterday = (datetime.now())

    context = {

        "now": yesterday,
        "orders": Order.objects.select_related('client').prefetch_related('products').all(),
    }
    return render(request, 'shopapp/orders_list.html', context=context)


from django.shortcuts import render

# Create your views here.
