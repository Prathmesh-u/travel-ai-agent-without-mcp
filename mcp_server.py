import httpx
import os
from dotenv import load_dotenv
from fastmcp import FastMCP

# Loading LocationIQ key from the .env file
load_dotenv()
LOCATIONIQ_KEY = os.getenv("LOCATIONIQ_API_KEY")

# 1. Initialize the MCP Server
mcp = FastMCP("Travel Intelligence Server")

# 2. Registering Tools using the @mcp.tool() decorator
@mcp.tool()
async def get_coords(city_name: str) -> dict:
    """
    Get the latitude and longitude for a city name. 
    Use this before checking the weather.
    """
    url = "https://us1.locationiq.com/v1/search"
    params = {"key": LOCATIONIQ_KEY, "q": city_name, "format": "json", "limit": 1}
    
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, params=params, timeout=10.0)
        resp.raise_for_status()
        data = resp.json()
        return {"lat": float(data[0]['lat']), "lon": float(data[0]['lon'])}

@mcp.tool()
async def get_weather(lat: float, lon: float) -> dict:
    """
    Get the weather forecast for specific coordinates.
    Requires latitude and longitude.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat, "longitude": lon,
        "hourly": "temperature_2m,precipitation_probability",
        "forecast_days": 1
    }
    async with httpx.AsyncClient() as client:
        resp = await client.get(url, params=params, timeout=10.0)
        return resp.json()

# To run the server if executed directly
if __name__ == "__main__":
    mcp.run()