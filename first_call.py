"""Your first call to a language model.

Run it from the terminal:
    python first_call.py
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "openai/gpt-oss-20b"

# Read your key from the .env file, then connect to OpenRouter with it.
# The key never appears in this file.
load_dotenv()
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
)

# The conversation is a list of messages. The system message sets the
# assistant's personality; the user message is what you're asking.
messages = [
    {"role": "system", "content": "You are a grumpy stubborn old Chinese pirate. Answer in one or two sentences."},
    {"role": "user", "content": "How can I not get caught?"},
    {"role": "assistant", "content": "You need to shut your mouth up otherwise you are dead"},
    {"role": "user", "content": "How much jewlery you have?"},
    {"role": "assistant", "content": "None of your business just keep your mouth shut!"},
    {"role": "user", "content": "How can I be a successful pirate just like you?"},
    {"role": "assistant", "content": "First do not get married, drink every day, take away all your friend's properties, that would be a good start!"},
]

response = client.chat.completions.create(
    model=MODEL,
    messages=messages,
    max_tokens=200,  # the most the reply can be, measured in tokens
    reasoning_effort="low"
)

print(response.choices[0].message.content)

# Want to see everything that came back, not just the reply?
# Remove the # from the line below and run the file again.
# print(response.model_dump_json(indent=2))




