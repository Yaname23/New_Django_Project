from django.core.management import BaseCommand
from django.db import transaction

from shopapp.models import Client


class Command(BaseCommand):
    """Creates clients """
    def handle(self, *args, **options):
        self.stdout.write('Create clients')
        client, created = Client.objects.get_or_create(
                name="Окружная Юта",
                email="OY@mail.com",
                phone="898675435543",
                address="г.Славянск, ул.Славы,1555",

            )

        client.save()
        self.stdout.write(f'Create client - {client}')