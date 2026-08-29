import streamlit as st
import anthropic
import pandas as pd

client = anthropic.Anthropic()

def build_data_summary(df):
    summary = f"Columns: {list(df.columns)}\n\n"
    summary += f"Number of rows: {len(df)}\n\n"
    summary += f"Data types:\n{df.dtypes.to_string()}\n\n"
    summary += f"First 10 rows:\n{df.head(10).to_string()}\n\n"
    summary += f"Summary statistics:\n{df.describe(include='all').to_string()}"
    return summary

def ask_about_data(data_summary, question):
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=800,
        system="You are a data analyst assistant. You'll be given a summary of a CSV file (columns, sample rows, and statistics) and a question. Answer clearly and concisely based only on the data provided. If the data doesn't contain enough information to answer, say so.",
        messages=[
            {"role": "user", "content": f"Here is the data:\n\n{data_summary}\n\nQuestion: {question}"}
        ],
    )
    return response.content[0].text

st.set_page_config(page_title="CSV Data Analyzer", page_icon="📊")
st.title("📊 CSV Data Analyzer")
st.write("Upload a CSV and ask questions about it in plain English.")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Preview:")
    st.dataframe(df.head())

    question = st.text_input("Ask a question about this data", placeholder="e.g. What's the average value in the price column?")

    if st.button("Ask"):
        if question.strip() == "":
            st.warning("Please enter a question first.")
        else:
            with st.spinner("Analyzing..."):
                data_summary = build_data_summary(df)
                answer = ask_about_data(data_summary, question)
            st.subheader("Answer")
            st.write(answer)
            