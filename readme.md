# 🌍 AI Travel Decision Intelligence Agent

## 🚀 Overview
The **AI Travel Decision Intelligence Agent** is a next-generation predictive assistant designed to move beyond simple weather lookups. It analyzes real-world conditions between two cities to determine the "suitability" of a trip. 

The system leverages **Pydantic AI** for structured reasoning and the **Gemini 1.5 Flash** model to orchestrate a multi-step workflow. It doesn't just provide data; it provides **Intelligence**—explaining *why* a certain travel window is better or safer.

---

## 🏗️ System Architecture & Flow
The system is built on a **Modular Micro-Tool Architecture**. Instead of one giant script, we separate the "thinking" (Agent) from the "doing" (Services).

### The Intelligence Loop:
1.  **User Input:** "Can I drive from Chennai to Bangalore today?"
2.  **Decomposition:** The Agent recognizes it needs coordinates for two cities.
3.  **Tool Execution (Step 1):** Calls `tool_get_coords` for "Chennai" then "Bangalore".
4.  **Tool Execution (Step 2):** Uses the returned coordinates to call `tool_get_weather`.
5.  **Reasoning:** The Agent analyzes the rain probability, wind, and visibility.
6.  **Structured Output:** The Agent maps its findings into a strictly typed `TravelPlan` object.

---

## 📂 Module Breakdown

### 1. `services.py` (The Sensory Layer)
This module acts as the agent's "eyes and ears." It contains the raw logic for communicating with the outside world.
*   **LocationIQ Integration:** Converts natural language city names into precise Latitude/Longitude. This is critical because weather APIs only understand coordinates.
*   **Open-Meteo Integration:** Fetches high-resolution hourly forecasts. We specifically target `precipitation_probability` to feed the agent's risk-assessment logic.
*   **Decoupling:** By keeping this separate, we can swap LocationIQ for Google Maps or Open-Meteo for AccuWeather without touching the AI's "brain."

### 2. `agent_brain.py` (The Cognitive Layer)
This is where the "AI Engineering" happens. 
*   **Pydantic AI Agent:** We define an agent with a specific `result_type`. This forces the LLM to output valid JSON that matches our `TravelPlan` class, ensuring the UI never breaks.
*   **Tool Binding:** The `@agent.tool` decorators "register" our Python functions into the LLM's context. The LLM now "knows" it has the power to check weather and coordinates.
*   **System Prompting:** We provide a "Senior Strategist" personality, instructing the agent on specific logic—for example, "If rain > 40%, deduct 3 points from the score."

### 3. `main.py` (The Operational Layer)
This is the heartbeat of the application.
*   **Async Orchestration:** AI Agents are "I/O bound" (they spend time waiting for APIs). We use `asyncio` to ensure the system is fast and non-blocking.
*   **Resilience (Exponential Backoff):** Free-tier APIs often return `429 Too Many Requests`. This module contains a retry loop that waits and tries again if the server is busy, making the agent "self-healing."
*   **Windows Compatibility:** Includes specific event-loop policies to prevent crashes on Windows machines during network requests.

---

## 🛠️ Tech Stack
*   **Orchestration:** [Pydantic AI](https://ai.pydantic.dev/) (Modern, Type-Safe Agent Framework)
*   **LLM:** Google Gemini 1.5 Flash (Optimized for speed and tool-calling)
*   **APIs:** LocationIQ (Geocoding), Open-Meteo (Weather)
*   **Environment:** Python 3.10+, `python-dotenv`, `httpx`

---

## 🏁 How to Run
1.  **Clone the project** and navigate to the directory.
2.  **Create a `.env` file** with your `GEMINI_API_KEY` and `LOCATIONIQ_API_KEY`.
3.  **Install dependencies:**
    ```bash
    pip install pydantic-ai httpx python-dotenv
    ```
4.  **Execute:**
    ```bash
    python main.py
    ```

---

## 🔮 Roadmap: Moving to MCP
The current version uses "Manual Tools." The next phase involves **Model Context Protocol (MCP)**This is a **Production-Grade Travel Intelligence System** designed as a modular AI Agent. Unlike a static application, this agent uses **ReAct (Reasoning and Acting)** logic to dynamically fetch real-time data from disparate sources (Geocoding and Weather) to calculate travel risk and provide structured, human-readable recommendations.

---