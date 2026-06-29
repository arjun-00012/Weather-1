import requests
from django.shortcuts import render

API_KEY = "79cb40054433da1e765f8fc0044728c7"

def weather_view(request):

    weather = None

    if request.method == "POST":

        city = request.POST.get("city")

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)

        if response.status_code == 200:
            weather = response.json()
        else:
            weather = {"message": "City not found or Invalid API Key"}

    return render(request, "index.html", {"weather": weather})