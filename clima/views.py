import json
from urllib.request import urlopen

from django.http import JsonResponse
from django.shortcuts import render


def ver(request):
    return render(request, "clima/ver.html")


def api_clima_actual(request):
    """
    API simple que consulta Open-Meteo (sin API key) y retorna el clima actual.

    """
    lat = request.GET.get("lat", "-2.170998")   # Quito
    lon = request.GET.get("lon", "-79.922356")  # Quito

    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        "&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
        "&timezone=auto"
    )

    try:
        with urlopen(url, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))

        current = data.get("current", {})
        result = {
            "ok": True,
            "lat": lat,
            "lon": lon,
            "timezone": data.get("timezone"),
            "current": {
                "time": current.get("time"),
                "temperature_2m": current.get("temperature_2m"),
                "relative_humidity_2m": current.get("relative_humidity_2m"),
                "wind_speed_10m": current.get("wind_speed_10m"),
            },
        }
        return JsonResponse(result)

    except Exception as ex:
        return JsonResponse(
            {"ok": False, "error": str(ex)},
            status=500
        )