from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from .models import Log
import pandas as pd
from collections import Counter
import matplotlib.pyplot as plt
import io


# 🔥 Risk Logic
def calculate_risk(logs):
    failed_count = logs.filter(status="FAILED").count()

    if failed_count > 5:
        return "HIGH"
    elif failed_count >= 3:
        return "MEDIUM"
    return "LOW"


# 📥 Upload Logs
def upload_logs(request):
    if request.method == 'POST':
        file = request.FILES.get('file')

        if not file:
            return JsonResponse({"error": "No file uploaded"}, status=400)

        df = pd.read_csv(file)

        for _, row in df.iterrows():
            Log.objects.create(
                ip_address=row['ip_address'],
                username=row['username'],
                status=row['status'],
                timestamp=row['timestamp']
            )

        return JsonResponse({"message": "Logs uploaded successfully"})

    return render(request, 'upload.html')


# 🛡️ Detect Threat
def detect_threat(request):
    ip = request.GET.get('ip')

    logs = Log.objects.filter(ip_address=ip)

    if not logs.exists():
        return JsonResponse({"message": "No logs found for this IP"})

    return JsonResponse({
        "ip": ip,
        "failed_attempts": logs.filter(status="FAILED").count(),
        "risk": calculate_risk(logs)
    })


# 🚨 Suspicious IPs
def suspicious_ips(request):
    ips = Log.objects.values_list('ip_address', flat=True).distinct()
    result = []

    for ip in ips:
        logs = Log.objects.filter(ip_address=ip)
        if calculate_risk(logs) == "HIGH":
            result.append(ip)

    return JsonResponse({"suspicious_ips": result})


# ⏱️ Peak Attack Time
def peak_attack_time(request):
    logs = Log.objects.filter(status="FAILED")

    hours = [log.timestamp.hour for log in logs]

    if not hours:
        return JsonResponse({"message": "No data"})

    most_common = Counter(hours).most_common(1)[0][0]

    return JsonResponse({"peak_attack_hour": most_common})


# 🔐 Block IP
def block_ip(request):
    ip = request.GET.get('ip')

    logs = Log.objects.filter(ip_address=ip)

    if not logs.exists():
        return JsonResponse({"message": "IP not found"})

    if calculate_risk(logs) == "HIGH":
        logs.update(is_blocked=True)
        return JsonResponse({"message": f"{ip} blocked"})

    return JsonResponse({"message": "IP not high risk"})


# 📊 Dashboard with Matplotlib
def dashboard(request):
    logs = Log.objects.all()

    # Count failed vs success
    failed = logs.filter(status="FAILED").count()
    success = logs.filter(status="SUCCESS").count()

    labels = ['FAILED', 'SUCCESS']
    values = [failed, success]

    # Create plot
    plt.figure()
    plt.bar(labels, values)

    plt.title("Login Attempts")
    plt.xlabel("Status")
    plt.ylabel("Count")

    # Save image
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)

    return HttpResponse(buffer, content_type='image/png')