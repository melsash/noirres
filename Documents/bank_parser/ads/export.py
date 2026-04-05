import io
from openpyxl import Workbook
from openpyxl.styles import Font
from .models import Ad


def export_ads_to_excel():
    wb = Workbook()
    ws = wb.active
    ws.title = "Ads"

    ws.append(["Bank", "Text", "URL", "Status", "Created At"])
    for cell in ws[1]:
        cell.font = Font(bold=True)

    ads = Ad.objects.all()
    for ad in ads:
        ws.append([
            ad.bank,
            ad.text,
            ad.url,
            ad.status,
            ad.created_at.strftime("%Y-%m-%d %H:%M")
        ])

    for column in ws.columns:
        max_length = 0
        col = column[0].column_letter
        for cell in column:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))
        ws.column_dimensions[col].width = max_length + 2

    ws.auto_filter.ref = ws.dimensions

    stats_ws = wb.create_sheet(title="Stats")
    total = Ad.objects.count()
    new_count = Ad.objects.filter(status="NEW").count()
    updated_count = Ad.objects.filter(status="UPDATED").count()
    deleted_count = Ad.objects.filter(status="DELETED").count()

    stats_ws.append(["Metric", "Value"])
    stats_ws.append(["Total Ads", total])
    stats_ws.append(["New", new_count])
    stats_ws.append(["Updated", updated_count])
    stats_ws.append(["Deleted", deleted_count])

    for cell in stats_ws[1]:
        cell.font = Font(bold=True)

    for column in stats_ws.columns:
        max_length = 0
        col = column[0].column_letter
        for cell in column:
            if cell.value:
                max_length = max(max_length, len(str(cell.value)))
        stats_ws.column_dimensions[col].width = max_length + 2

    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return buf