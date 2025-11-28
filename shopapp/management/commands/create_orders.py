from typing import Sequence

from django.core.management import BaseCommand


from shopapp.models import Product, Order, Client


class Command(BaseCommand):

    def handle(self, *args, **options):
        self.stdout.write('Create order with products')
        client = Client.objects.get(name='Бубликова Малина')
        products = Product.objects.get(name='Масло оливковое')
        sum_orders = products.price

        # products: Sequence[Product] = Product.objects.defer("desctiption", "price", "quantity", "created_at").all()
        order, created = Order.objects.get_or_create(
            client=client,
            products=products,
            sum_order=sum_orders,

        )

        order.save()
        self.stdout.write(f'Create order - {order}')