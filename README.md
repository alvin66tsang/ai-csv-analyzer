### AI CSV Analyzer
An intelligent data conversation tool that allows users to upload CSV files and interact with their data using natural language. This application uses LangChain, OpenAI (GPT-4o-mini), and Streamlit to generate text answers, data tables, and dynamic charts (Bar, Line, Scatter).

## Features
Natural Language Querying: Ask questions like "What is the average spending score by profession?" or "Show me the distribution of annual income."
Intelligent Data Visualization: Automatically detects when a user wants a chart and returns structured JSON to render:

📈 Line Charts
📊 Bar Charts
📍 Scatter Plots

Structured Outputs: Uses a custom prompt template to ensure the AI always responds in a parseable JSON format.
Pandas Integration: Leverages the power of python_repl_ast to perform complex data manipulations on the fly.

## Architecture
The app follows a structured pipeline:
Data Ingestion: User uploads a CSV via Streamlit.
Agent Logic: A create_pandas_dataframe_agent processes the query.
Prompt Engineering: A strict PROMPT_TEMPLATE forces the agent to return data in a specific JSON schema:
JSON
{
  "line": {
    "columns": ["X-Axis", "Y-Axis"],
    "data": [["Label", 10], ["Label", 20]]
  }
}
Frontend Rendering: Streamlit parses the JSON and renders the appropriate st.dataframe or st.chart component.

## Getting Started
Prerequisites
Python 3.10+
OpenAI API Key

# Installation
Clone the repository:
git clone https://github.com/alvin66tsang/ai-csv-analyzer.git
cd ai-csv-analyzer
Create and activate a virtual environment:
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate

Install dependencies:
pip install -r ./requirements.txt

Running the App:
streamlit run main.py

## Configuration
The agent requires allow_dangerous_code=True to execute the Python logic needed for data analysis. Ensure your environment is secured when deploying.
Python
df_agent = create_pandas_dataframe_agent(
    llm=model,
    df=df,
    agent_type="openai-tools",
    allow_dangerous_code=True
)