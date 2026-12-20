from langchain.tools import tool
from langchain_groq import ChatGroq
import os
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
load_dotenv()


llm = ChatGroq(model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"), temperature=0)



@tool
def get_stock_price(ticker: str) -> str:
    """Get the latest stock price for a company."""

    # Dummy data for demonstration
    prices = {
        "TCS": 3450.50,
        "INFY": 1650.25
    }

    return str(prices.get(ticker, "Not found"))


llm_with_tools = llm.bind_tools([get_stock_price])

response = llm_with_tools.invoke([
    HumanMessage(content="What is the stock price of TCS?")
])

print(response.tool_calls)