# 🌍 AI Travel Intelligence System (MCP Architecture Edition)

## 🚀 Overview
This project represents a modern, production-grade AI Agent built on the **Model Context Protocol (MCP)**. 

Instead of hardcoding API requests directly into the AI's logic loop, this system separates concerns into a **Client-Server Architecture**. The AI (Client) connects to an independent Tool Server (MCP), asks what tools are available, and executes them dynamically.

## 🏗️ The Paradigm Shift: Why MCP?
In traditional AI development, if an external API changes, you have to rewrite the AI Agent's code. 
With MCP, the Agent is completely decoupled from the data sources:
*   **The Agent (Brain):** Only knows how to reason, plan, and communicate.
*   **The MCP Server (Hands):** Only knows how to fetch data (Coordinates, Weather).

If we want to add Flight Tracking tomorrow, we just update the MCP Server. The AI Agent will automatically discover the new tool upon connecting, requiring **zero code changes** to the core AI logic.

## 🧠 System Architecture

```text
[ User Query ]  ➔  [ Pydantic AI Agent ]
                             |
                     (MCP Protocol / JSON-RPC)
                             |
                   [ FastMCP Tool Server ]
                    /                   \
        [@tool: get_coords]        [@tool: get_weather]
                |                       |
          (LocationIQ API)         (Open-Meteo API)