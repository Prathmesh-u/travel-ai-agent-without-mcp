import httpx
import os
from dotenv import load_dotenv

load_dotenv()
LOCATIONIQ_KEY = os.getenv("LOCATIONIQ_API_KEY")

async def get_coords(city_name: str):
    """Converts city to lat/lon using LocationIQ."""
    url = "https://us1.locationiq.com/v1/search"
    params = {"key": LOCATIONIQ_KEY, "q": city_name, "format": "json", "limit": 1}
    
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, params=params, timeout=10.0)
        resp.raise_for_status()
        data = resp.json()
        return {"lat": float(data[0]['lat']), "lon": float(data[0]['lon'])}

async def get_weather(lat: float, lon: float):
    """Fetches weather from Open-Meteo (No Key Required)."""
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat, "longitude": lon,
        "hourly": "temperature_2m,precipitation_probability",
        "forecast_days": 1
    }
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, params=params, timeout=10.0)
        return resp.json()