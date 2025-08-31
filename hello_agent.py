import os
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel

# Load environment variables from .env file
load_dotenv()

external_client: AsyncOpenAI = AsyncOpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url=os.getenv("GEMINI_BASE_URL")
)

llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client,
)

math_agent: Agent = Agent(name="Math Agent",
                   instructions="You are a math agent that can solve math problems.",
                   model=llm_model
                   )

def main():
    result: Runner =  Runner.run_sync(math_agent, 
                                      "What is the square root of 144?"
                                      )

    print(result.final_output)


if __name__ == "__main__":
    main()
