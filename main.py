import asyncio
import sys
import os
from agent import agent

# Fix for Windows Async
if sys.platform.startswith('win'):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

async def run_travel_agent():
    print("🚦 AI Travel Agent Starting...")
    query = "Travel from Chennai to Bangalore today. Is it safe from rain?"
    
    max_retries = 3
    delay = 10  # Start with 10s wait for Free Tier
    
    for i in range(max_retries):
        try:
            result = await agent.run(query)
            print("\n" + "═"*40)
            print(f"📍 {result.data.source} -> {result.data.destination}")
            print(f"🛡️  Safety Score: {result.data.safety_score}/10")
            print(f"🌤️  Weather: {result.data.weather_summary}")
            print(f"💡 Recommendation: {result.data.recommendation}")
            print("═"*40)
            break
        except Exception as e:
            if "429" in str(e):
                print(f"⚠️  Rate limit hit. Sleeping {delay}s...")
                await asyncio.sleep(delay)
                delay *= 2 # Exponential backoff
            else:
                print(f"❌ Error: {e}")
                break

if __name__ == "__main__":
    asyncio.run(run_travel_agent())