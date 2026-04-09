from django.contrib import admin
from django.urls import path
from analyzer.views import (
    upload_logs,
    detect_threat,
    suspicious_ips,
    peak_attack_time,
    block_ip,
    dashboard
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('upload-logs/', upload_logs),
    path('detect-threat/', detect_threat),
    path('suspicious-ips/', suspicious_ips),
    path('peak-attack-time/', peak_attack_time),
    path('block-ip/', block_ip),
    path('dashboard/', dashboard),
]   