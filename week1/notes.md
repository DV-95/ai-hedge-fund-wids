# Week 1 – Notes 

## What I learnt
- Introduction to LLMs, what is a GPT and basics of the transformer architecture.
- Basics of prompt engineering: clear instructions, examples and structured outputs.
- Introduction to LangChain and how it connects LLMs with external tools.
- Using Groq as the LLM provider through `ChatGroq`.
- Tool calling using `@tool`, `bind_tools()` and function arguments.
- LangChain message types: `SystemMessage`, `HumanMessage`, `AIMessage` and `ToolMessage`.
- Pydantic basics: `BaseModel`, `Field`, type annotations, optional fields and validation.
- Using yfinance to retrieve stock prices and financial ratios.

## What I implemented

Implemented a tool:
- `get_ratios`: Retrieves P/E, profit margin and debt-to-equity from yfinance.


## Agent Evaluation

Tested the agent with: *"Is TCS more profitable than Infosys right now?"*

The agent correctly called the required tools, retrieved both companies' financial ratios and compared their profit margins (18.22% vs 16.22%).

**What it got right:** Correct tool selection, ticker identification, numerical comparison and structured output. I checked and compared the raw tool outputs and what the LLM responded with.

**Limitations:** It concluded that TCS was more profitable overall based only on profit margins. Higher profit margin means better profit relative to the revenue,  not necessarily higher absolute profit. The question didn't specify if it is talking about margins or absolute profit. It also trusted the retrieved data from our written tools without any verification.
