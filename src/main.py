print("GEN IMPORTS")
from dotenv import load_dotenv
import pandas as pd
import os
import asyncio
load_dotenv()
if not os.getenv("OPENAI_API_KEY"):
    print("WARNING: OPENAI_API_KEY not found in environment variables")
    print("Please set your OpenAI API key in a .env file or environment variable")
    print("Setting dummy key for testing...")
    os.environ["OPENAI_API_KEY"] = "sk-dummy-key-for-testing"
print('LLAMA IMPORTS')
from prompts import instruction_str, new_prompt, context
print('LLAMA IMPORTS (1)')
from note_engine import note_engine
print('LLAMA IMPORTS (2)')
from llama_index.experimental.query_engine import PandasQueryEngine
print('LLAMA IMPORTS (3)')
from llama_index.core.tools import QueryEngineTool, ToolMetadata
print('LLAMA IMPORTS (4)')
from llama_index.core.agent import ReActAgent
print('LLAMA IMPORTS (5)')
from llama_index.llms.openai import OpenAI
print('LLAMA IMPORTS (6)')
from pdf import canada_engine


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
print(f"ROOT: {ROOT}")

population_path = os.path.join(ROOT, "data", "WorldPopulation2023.csv")
population_df = pd.read_csv(population_path)
print('READ_PDF')

population_query_engine = PandasQueryEngine(
    df=population_df, verbose=True, instruction_str=instruction_str
)
population_query_engine.update_prompts({"pandas_prompt": new_prompt})
# res = population_query_engine.query("what is the population of canada")

print('TOOLS_SETUP_START')
tools = [
    note_engine,
    QueryEngineTool(
        query_engine=population_query_engine,
        metadata=ToolMetadata(
            name="population_data",
            description="REQUIRED for population queries: Local CSV data with 2023 world population statistics for all countries. Use this for ANY population-related questions.",
        ),
    ),
    QueryEngineTool(
        query_engine=canada_engine,
        metadata=ToolMetadata(
            name="canada_data",
            description="REQUIRED for Canada queries: Local PDF with comprehensive Canada information from Wikipedia. Use this for ANY Canada-specific questions.",
        ),
    ),
]
print('TOOLS_SETUP_COMPLETE')
llm = OpenAI(model="gpt-4o-mini")
agent = ReActAgent(tools=tools, llm=llm, verbose=True, system_prompt=context)
print('AGENT_SETUP')

async def main():
    print('MAIN')
    while (prompt := input("Enter a prompt ( q to quit):")) != "q":
        result = await agent.run(prompt)
        print(result)

if __name__ == "__main__":
    print('STARTING')
    asyncio.run(main())
