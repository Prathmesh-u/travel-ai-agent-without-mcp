from pydantic import BaseModel, Field
from pydantic_ai import Agent, RunContext
from pydantic_ai.models.gemini import GeminiModel
import os
import services

# Structured Output for the UI
class TravelPlan(BaseModel):
    source: str
    destination: str
    safety_score: int = Field(description="1-10 rating")
    weather_summary: str
    recommendation: str
    warnings: list[str]

model = GeminiModel('gemini-2.5-flash', api_key=os.getenv("GEMINI_API_KEY"))

agent = Agent(
    model,
    result_type=TravelPlan,
    system_prompt=(
        "You are an AI Travel Intelligence Agent. "
        "1. Get coordinates for source and destination. "
        "2. Check weather for both. "
        "3. Evaluate travel safety (High rain = Low score). "
        "4. Return a structured travel plan."
    )
)

@agent.tool
async def tool_get_coords(ctx: RunContext, city: str):
    return await services.get_coords(city)

@agent.tool
async def tool_get_weather(ctx: RunContext, lat: float, lon: float):
    return await services.get_weather(lat, lon)