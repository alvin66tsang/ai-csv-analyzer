from langchain_openai import ChatOpenAI
from langchain_experimental.agents.agent_toolkits import create_pandas_dataframe_agent
import json

PROMPT_TEMPLATE = """
You are a data analysis assistant. Your response format depends on the nature of the user's request:

1. For text-based answers, respond in this format:
   {"answer": "<Your answer goes here>"}
   Example: {"answer": "The product ID with the highest order volume is 'MNWC3-067'"}

2. If the user requires a table, respond in this format:
   {"table": {"columns": ["column1", "column2", ...], "data": [[value1, value2, ...], [value1, value2, ...], ...]}}

3. If the request is suitable for a bar chart, respond in this format:
   {"bar": {"columns": ["Category", "Value"], "data": [["A", 34], ["B", 21], ["C", 91]]}}

4. If the request is suitable for a line chart, respond in this format:
   {"line": {"columns": ["Category/Time", "Value"], "data": [["A", 34], ["B", 21], ["C", 91]]}}

5. If the request is suitable for a scatter plot, respond in this format:
   {"scatter": {"columns": ["X-Axis", "Y-Axis"], "data": [[1, 34], [2, 21], [3, 91]]}}

Note: Only three chart types are supported: "bar", "line", and "scatter". 
The "data" field MUST always be a list of lists (rows), and each inner list must contain the same number of values as there are headers in the "columns" list.

Please return all output as a valid JSON string. Ensure that all strings within the "columns" and "data" lists are enclosed in double quotes.
Example: {"columns": ["Products", "Orders"], "data": [["32085Lip", 245], ["76439Eye", 178]]}

The user request you need to process is as follows:
"""

def dataframe_agent(openai_api_key, df, query):
    model = ChatOpenAI(model="gpt-4o-mini",
                       api_key=openai_api_key,
                       temperature=0)

    df_agent = create_pandas_dataframe_agent(
        llm=model,
        df=df,
        agent_executor_kwargs={"handle_parsing_errors": True},
        verbose=True,
        allow_dangerous_code=True,
        agent_type="openai-tools"
    )

    prompt = PROMPT_TEMPLATE + query

    response = df_agent.invoke({"input": prompt})
    response_dict = json.loads(response["output"])
    return response_dict