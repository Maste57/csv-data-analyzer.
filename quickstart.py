import anthropic
import json

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1000,
    system="You are a helpful assistant. Always respond with ONLY valid JSON, no other text, no markdown formatting, no code fences.",
    messages=[
        {"role": "user", "content": "Give me 3 tips for finding freelance clients. Respond as JSON with this exact structure: {\"tips\": [{\"title\": \"...\", \"description\": \"...\"}]}"}
    ],
)

raw_text = message.content[0].text
print("Raw response:")
print(raw_text)

data = json.loads(raw_text)
print("\nParsed data:")
for tip in data["tips"]:
    print(f"- {tip['title']}: {tip['description']}")