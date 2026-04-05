from django.core.management.base import BaseCommand
from ads.export import export_ads_to_excel


class Command(BaseCommand):
    help = "Export ads to Excel"

    def handle(self, *args, **kwargs):
        export_ads_to_excel()
        self.stdout.write(self.style.SUCCESS("Export done"))