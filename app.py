import streamlit as st
import anthropic
import json

client = anthropic.Anthropic()

SYSTEM_PROMPT = """You are a support ticket triage assistant. Given a customer message, classify it and respond with ONLY valid JSON, no other text, no markdown formatting.

Use this exact structure:
{
  "category": "one of: order_issue, complaint, billing, general_question, urgent, spam",
  "priority": "one of: low, medium, high, urgent",
  "summary": "one sentence summary of what they need",
  "suggested_response": "a short, friendly draft reply"
}"""

def categorize_ticket(message):
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": message}],
    )
    raw = response.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()
    return json.loads(raw)

st.set_page_config(page_title="Support Ticket Triage", page_icon="📥")
st.title("📥 Support Ticket Triage")
st.write("Paste a customer message below and get instant category, priority, and a suggested reply.")

message = st.text_area("Customer message", height=150, placeholder="e.g. My order still hasn't arrived and I need it by Friday...")

if st.button("Categorize"):
    if message.strip() == "":
        st.warning("Please paste a message first.")
    else:
        with st.spinner("Analyzing..."):
            result = categorize_ticket(message)
        st.subheader("Results")
        col1, col2 = st.columns(2)
        col1.metric("Category", result["category"])
        col2.metric("Priority", result["priority"])
        st.write("**Summary:**", result["summary"])
        st.write("**Suggested response:**")
        st.info(result["suggested_response"])