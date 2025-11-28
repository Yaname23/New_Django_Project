from django.core.management import BaseCommand

from shopapp.models import Product


class Command(BaseCommand):
    """Creates products """
    def handle(self, *args, **options):
        self.stdout.write('Create products')

        product, created = Product.objects.get_or_create(
            name="Масло сливочное ",
            description="120 гр",
            price=222,
            quantity=123,

        )

        product.save()
        self.stdout.write(self.style.SUCCESS(f'Products created - {product}'))