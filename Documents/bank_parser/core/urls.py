from django.contrib import admin
from django.urls import path
from ads.views import ads_list, stats_view, api_ads, api_stats, api_export, api_parse

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", ads_list),
    path("stats/", stats_view, name="stats"),
    path("api/ads/", api_ads),
    path("api/stats/", api_stats),
    path("api/export/", api_export),
    path("api/parse/", api_parse),
]