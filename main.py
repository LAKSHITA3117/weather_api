import json
from urllib.parse import quote
from urllib.request import urlopen
city=input("City: ").strip()
try:
    u="https://geocoding-api.open-meteo.com/v1/search?name="+quote(city)+"&count=1"
    with urlopen(u,timeout=15) as r: places=json.loads(r.read())["results"]
    if not places: raise ValueError("City not found.")
    p=places[0]
    u=f"https://api.open-meteo.com/v1/forecast?latitude={p['latitude']}&longitude={p['longitude']}&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    with urlopen(u,timeout=15) as r: w=json.loads(r.read())["current"]
    print(p["name"],p.get("country",""),"\nTemperature:",w["temperature_2m"],"C\nHumidity:",w["relative_humidity_2m"],"%\nWind:",w["wind_speed_10m"],"km/h")
except Exception as e: print("Weather lookup failed:",e)
