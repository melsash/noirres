from django.shortcuts import render
from django.db.models import Count
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Ad
from .export import export_ads_to_excel


def ads_list(request):
    bank = request.GET.get("bank")
    status = request.GET.get("status")
    ads = Ad.objects.all()
    if bank:
        ads = ads.filter(bank=bank)
    if status:
        ads = ads.filter(status=status)
    return render(request, "ads/list.html", {
        "ads": ads,
        "selected_bank": bank,
        "selected_status": status,
    })

def stats_view(request):
    stats = Ad.objects.values("status").annotate(count=Count("id"))
    return render(request, "ads/stats.html", {
        "stats": stats
    })
# ── API для Nuxt

@api_view(["GET"])
def api_ads(request):
    bank = request.GET.get("bank")
    status = request.GET.get("status")
    date_from = request.GET.get("date_from")
    date_to = request.GET.get("date_to")
    keyword = request.GET.get("keyword")

    ads = Ad.objects.all().order_by("-created_at")

    if bank:
        ads = ads.filter(bank=bank)
    if status:
        ads = ads.filter(status=status)
    if date_from:
        ads = ads.filter(created_at__date__gte=date_from)
    if date_to:
        ads = ads.filter(created_at__date__lte=date_to)
    if keyword:
        ads = ads.filter(text__icontains=keyword)

    data = [
        {
            "id": ad.id,
            "bank": ad.bank,
            "text": ad.text,
            "url": ad.url,
            "status": ad.status,
            "created_at": ad.created_at.strftime("%d.%m.%Y %H:%M"),
            "updated_at": ad.updated_at.strftime("%d.%m.%Y %H:%M"),
        }
        for ad in ads
    ]
    return Response(data)


@api_view(["GET"])
def api_stats(request):
    by_status = Ad.objects.values("status").annotate(count=Count("id"))
    by_bank = Ad.objects.values("bank").annotate(count=Count("id"))

    return Response({
        "total": Ad.objects.count(),
        "by_status": list(by_status),
        "by_bank": list(by_bank),
    })


@api_view(["GET"])
def api_export(request):
    buf = export_ads_to_excel()
    response = HttpResponse(
        buf.read(),
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    response["Content-Disposition"] = 'attachment; filename="ads_export.xlsx"'
    return response


import threading
from django.core.management import call_command

@api_view(["POST"])
def api_parse(request):
    threading.Thread(target=call_command, args=("parse_ads",)).start()
    return Response({"detail": "Парсинг запущен"})