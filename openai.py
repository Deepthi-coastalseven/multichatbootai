from dotenv import load_dotenv
from groq import Groq
load_dotenv()
client = Groq()
resp = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system", "content": "you are a  patient python tutorial.answer in 5 lines"},
        {"role": "user", "content": "what is list comprehension?"},
    ],
    temperature=0.7,
    top_p=0.9,
    max_tokens=200,
)
print(resp.choices[0].message.content )
