# CSV Data Analyzer

An AI-powered tool that answers plain-English questions about any uploaded CSV — no formulas, pivot tables, or spreadsheet expertise required.

## What it does

Upload any CSV file and ask questions about it in natural language. The tool reads the data and returns clear, direct answers — no need to know Excel functions or write code.

**Example questions:**
- "What's the average value in the price column?"
- "Which product had the highest sales last month?"
- "Summarize the trends in this data"

## Why it matters

Most small business owners have data — sales records, inventory, customer lists, expense logs — but limited time or skill to dig into it manually. This tool turns "I don't know how to find that in Excel" into "just ask."

**Example use cases:**
- Real estate agents: upload a leads spreadsheet, ask which leads haven't been followed up with recently
- Contractors: upload a project cost log, ask which jobs went over budget
- Small businesses: upload order data, ask about average order value by month

## Tech stack

- Python
- [Anthropic Claude API](https://www.anthropic.com) for natural-language data analysis
- [Streamlit](https://streamlit.io) for the web interface
- [pandas](https://pandas.pydata.org) for CSV parsing

## Running it locally

```bash
pip install anthropic streamlit pandas
export ANTHROPIC_API_KEY="your-key-here"
streamlit run csv_analyzer.py
```

## Example

**Input:** A CSV of sales records, question: "What's the average order value?"

**Output:** A direct, plain-English answer based on the actual data in the file — no manual calculation needed.

---

Built by James Stahl — open to freelance/contract work building AI-powered tools for small businesses. PM me for interest in work.
