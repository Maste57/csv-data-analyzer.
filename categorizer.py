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
    raw = response.content[0].text

    # Strip markdown code fences if Claude added them anyway
    cleaned = raw.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("```")[1]
        if cleaned.startswith("json"):
            cleaned = cleaned[4:]
        cleaned = cleaned.strip()

    print("Raw response was:")
    print(raw)
    print("---")

    return json.loads(cleaned)

if __name__ == "__main__":
    test_message = "Hi, I was wondering if I could get a discount because I bought so many lamps for a party this weekend."
    result = categorize_ticket(test_message)
    print(json.dumps(result, indent=2))