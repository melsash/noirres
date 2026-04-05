from django.core.management.base import BaseCommand
from ads.parser import parse_kaspi, parse_halyk


class Command(BaseCommand):
    help = "Parse ads from banks"

    def handle(self, *args, **kwargs):
        print("Парсер стартует...")

        parse_kaspi()
        parse_halyk()

        print("Парсер завершён")