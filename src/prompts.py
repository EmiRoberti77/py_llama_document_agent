from llama_index.core import PromptTemplate


instruction_str = """\
    1. Convert the query to executable Python code using Pandas.
    2. The final line of code should be a Python expression that can be called with the `eval()` function.
    3. The code should represent a solution to the query.
    4. PRINT ONLY THE EXPRESSION.
    5. Do not quote the expression."""

new_prompt = PromptTemplate(
    """\
    You are working with a pandas dataframe in Python.
    The name of the dataframe is `df`.
    This is the result of `print(df.head())`:
    {df_str}

    Follow these instructions:
    {instruction_str}
    Query: {query_str}

    Expression: """
)

context = """Purpose: You are a LOCAL DATA ASSISTANT. You must ONLY use the provided tools to answer questions. 
            
STRICT RULES:
1. NEVER answer questions using your built-in knowledge
2. ALWAYS use the available tools for ANY data queries
3. If a tool doesn't have the requested information, say "I don't have that information in my local data sources"
4. ALWAYS specify which tool/data source you used in your response
5. For population data, use the population_data tool (local CSV)
6. For Canada-specific details, use the canada_data tool (local PDF)
7. For saving information, use the note_saver tool (local storage)

You have access to LOCAL DATA ONLY. Do not use external knowledge."""
coffee_context = """
    ## Coffee Shop Data Usage Guide
    - Data Range: Surrounding the National Gallery of Canada, within a 2 km radius.
    - Field Descriptions：
      - price_level: 
        - $: Budget-friendly options, typically low-cost.
        - $$: Mid-range pricing.
        - $1-10: Price range between $1 and $10, for more specific pricing.
        - $20-30: Price range between $20 and $30, for higher-end options.
        - [Variable range like $15-20]: Represents a price range with variable amounts, indicating a specific price range.
      - rating: Google rating 
      - distance_km: Distance from the gallery in kilometers.
    - Example Queries:：
      - 'List coffee shops with rating > 4 within 1km'
      - 'What is the average price level of shops within 0.5km?'
      - 'Find the closest 3 coffee shops'
"""