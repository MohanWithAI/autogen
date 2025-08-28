from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv
import os
import asyncio
load_dotenv()

openrouter_key = os.getenv('OPENROUTER_API_KEY')

open_router_client = OpenAIChatCompletionClient(
    base_url="https://openrouter.ai/api/v1",
    model= "mistralai/mistral-small-3.2-24b-instruct",
    api_key = openrouter_key,
    model_info={
        "family":"mistral",
        "vision": True,
        "function_calling": True,
        "json_output": False
    }
)

assistant = AssistantAgent(
    name="helpful_agent",
    model_client=open_router_client,
    system_message="you are a helpful assistant"
)

async def chat(question):
    result = await assistant.run(task=question)
    print(result.messages[-1].content)

asyncio.run(chat("how are you?"))