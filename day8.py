from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

response = client.chat.completions.create(
    model = 'gpt-4o-mini',
    messages = [
        {'role':'system','content':'you are a helpful career advicer for software engineers in india who want to transition to AI Roles, Always give practical and specific advice.'},
        {'role':'user','content':'what skills should i learn first to become AI engineer'}
    ]
)

print(response.choices[0].message.content)