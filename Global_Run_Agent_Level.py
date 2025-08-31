import os
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_default_openai_client, set_tracing_disabled, set_default_openai_api
from agents.run import RunConfig
import asyncio

import utils.transport
import utils.session
load_dotenv()

"""
Agent Level:

external_client: AsyncOpenAI = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url=os.getenv("GEMINI_BASE_URL")
)

async def main():
    agent = Agent(
        name="Assistant",
        instructions="You only respond in Urdu.",
        model=OpenAIChatCompletionsModel(
            model="gemini-2.5-flash",
            openai_client=external_client
        )
    )
    
    result = await Runner.run(agent, "What is the capital of Pakistan?")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())

"""

"""
Run Level:

async def main():
    external_client = AsyncOpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url=os.getenv("GEMINI_BASE_URL")
    )

    llm_model = OpenAIChatCompletionsModel(
        model="gemini-2.5-flash",
        openai_client=external_client
    )

    config = RunConfig(
        model=llm_model,
        model_provider=external_client,
        tracing_disabled=True
    )

    agent = Agent(name="Assistant", instructions="You are a helpful assistant that can answer questions and help with tasks.")

    result = await Runner.run(agent, "Hello, how are you?", run_config=config)

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())

"""

# Global Run Level:

async def main():
    set_tracing_disabled(True)
    set_default_openai_api("chat_completions")

    external_client = AsyncOpenAI(
        api_key=os.getenv("GEMINI_API_KEY"),
        base_url=os.getenv("GEMINI_BASE_URL")
    )

    set_default_openai_client(external_client)

    agent = Agent(name="Assistant", instructions="You are a helpful assistant that can answer questions and help with tasks.", model="gemini-2.5-flash")

    result = await Runner.run(agent, "Hello, how are you?")

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
