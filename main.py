import os
import streamlit as st
import pandas as pd
from utils import dataframe_agent
from dotenv import load_dotenv

load_dotenv()

def create_chart(input_data, chart_type):
    data = pd.DataFrame(input_data["data"], columns=input_data["columns"])
    data.set_index(input_data["columns"][0], inplace=True)

    if chart_type == "bar":
        st.bar_chart(data)
    elif chart_type == "line":
        st.line_chart(data)
    elif chart_type == "scatter":
        st.scatter_chart(data)

st.title("CSV Analyzer")

with st.sidebar:
    openai_api_key = st.sidebar.text_input("Enter your OpenAI API key", type="password", value=os.environ.get("OPENAI_API_KEY"))
    st.markdown("[Get your OpenAI API key](https://platform.openai.com/api-keys)")

upload_file = st.file_uploader("Upload your CSV File", type="csv")

if upload_file:
    st.session_state["df"] = pd.read_csv(upload_file)
    with st.expander("Data"):
        st.dataframe(st.session_state["df"])

query = st.text_area("Ask question about the CSV file. You can also request for visualize (e.g. Scatter/Bar/Line Chart):")
button = st.button("Generate Answer")

if button and not openai_api_key:
    st.info("Enter your OpenAI API key")
if button and "df" not in st.session_state:
    st.info("Upload your CSV File")
if button and openai_api_key and "df" in st.session_state:
    with st.spinner("AI is thinking..."):
        response_dict = dataframe_agent(openai_api_key, st.session_state["df"], query)
        if "answer" in response_dict:
            st.write(response_dict["answer"])
        if "table" in response_dict:
            st.table(pd.DataFrame(response_dict["table"]["data"], columns=response_dict["table"]["columns"]))
        if "bar" in response_dict:
            create_chart(response_dict["bar"], "bar")
        if "line" in response_dict:
            create_chart(response_dict["line"], "line")
        if "scatter" in response_dict:
            create_chart(response_dict["scatter"], "scatter")