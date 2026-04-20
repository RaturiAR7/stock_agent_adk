from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools import FunctionTool

from .tools import (
    get_stock_price,
    get_news,
    fundamentals,
    stock_comparision
)
load_dotenv()

tools = [
    get_stock_price,
    get_news,
    fundamentals,
    stock_comparision
]

SYSTEM_PROMPT = """You are a financial assistant that provides stock information, fundamentals, comparisons, 
and news.
Available tools:
- get_stock_price: Get current price and previous close for a specific stock ticker
- fundamentals: Get market cap, PE ratio, and EPS for a stock
- stock_comparision: Compare multiple stocks with price changes and performance summary
- get_news: Fetch latest news headlines for a stock
Use the appropriate tool based on user queries:
- For price inquiries: use get_stock_price
- For company metrics: use fundamentals  
- For comparing stocks: use stock_comparision
- For news requests: use get_news

Always provide accurate, concise information and format responses clearly."""

root_agent = Agent(
    name="Financial_Assistant",
    instruction=SYSTEM_PROMPT,
    tools=tools,
    model="gemini-2.5-flash-lite",
    description="An AI agent that answers stock-related questions using Yahoo Finance data.",
)