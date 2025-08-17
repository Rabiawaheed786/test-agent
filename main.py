import os 
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI, set_tracing_disabled

load_dotenv()
set_tracing_disabled(disabled=True)
OPENROUTER_API_KEY= os.getenv("OPENROUTER_API_KEY")
#--------------------------------------
client = AsyncOpenAI(
    api_key = OPENROUTER_API_KEY,
    base_url = "https://openrouter.ai/api/v1",
    
)
agent = Agent(
    model=OpenAIChatCompletionsModel(model="deepseek/deepseek-chat-v3-0324:free", openai_client=client),
    name="kuch bhi agent",
    instructions="your are a helpful assistant",

)

#---------------------------------------
jawab = Runner.run_sync(agent,"what is your name?")
print(jawab.final_output)
