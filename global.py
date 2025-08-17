import asyncio
import os 
from dotenv import load_dotenv
from agents import Agent, RunConfig, Runner, OpenAIChatCompletionsModel, AsyncOpenAI, set_default_openai_api, set_tracing_disabled, set_default_openai_api, set_default_openai_client

load_dotenv()
set_tracing_disabled(disabled=True)
set_default_openai_api("chat_completions")
OPENROUTER_API_KEY= os.getenv("OPENROUTER_API_KEY")
#--------------------------------------

client = AsyncOpenAI(
        api_key = OPENROUTER_API_KEY,
        base_url = "https://openrouter.ai/api/v1",
    )

set_default_openai_client(client)
agent = Agent(
    
    name="kuch bhi agent",
    instructions="your are a helpful assistant",
    model="google/gemini-2.0-flash-exp:free", 
)

async def main():
    jawab =  Runner.run_sync(agent, "what is your name?")
    print(jawab.final_output)
