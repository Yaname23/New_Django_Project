
from django.urls import path
from .views import shop_index, about_me, home_page, info_list, orders_list

app_name = 'shopapp'

urlpatterns = [
    path("", shop_index, name='index'),
    path('home/', home_page, name='home'),
    path('about/', about_me, name='about'),
    path('info/', info_list, name='info_list'),
    path('orders/', orders_list, name='orders_list'),
]