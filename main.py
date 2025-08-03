import os
import asyncio
from dotenv import load_dotenv, find_dotenv

from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled

_: bool = load_dotenv(find_dotenv())

gemini_api_key: str | None = os.environ.get("GEMINI_API_KEY")

# print("api_key:", gemini_api_key)

# Tracing disabled
set_tracing_disabled(disabled=True)

# 1. Which LLM Service?
external_client: AsyncOpenAI = AsyncOpenAI(
    api_key = gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

# 2. Which LLM Model?
llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

math_agent: Agent = Agent(
    name = "Math Agent",
    instructions = "An agent that can solve math problems.",
    model = llm_model,

)

async def call_agent():
    # 3. Run the agent
    output = await Runner.run(starting_agent=math_agent, input="Is Maths Boring")
    print(output.final_output)

asyncio.run(call_agent())

# output = Runner.run_sync(starting_agent = math_agent, input = "What is square root")

# print(output.final_output)