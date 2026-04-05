from django.contrib import admin
from .models import Ad, AdHistory


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ("bank", "text", "status", "created_at")
    list_filter = ("bank", "status")
    search_fields = ("text",)


admin.site.register(AdHistory)