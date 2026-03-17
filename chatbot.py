from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

messages = [
    {'role':'system', 'content':"You are a learning assistant for neelamraju srinivas who is a software engineer learning AI integration. Only answer questions related to Python, AI, machine learning, and career advice for software engineers. If the user asks about anything else like movies, songs, cricket, or other topics, politely say 'I can only help you with AI learning and career related questions.'"}
]

print("chat bot is ready. Type 'quit' to exit.")

while True:
    user_input = input()

    if user_input.lower() == 'quit':
        print("Good bye Panthulu gaaru")
        break

    messages.append({'role':'user','content':user_input})

    response = client.chat.completions.create(
        model='gpt-4o-mini',
        messages=messages
    )

    reply = response.choices[0].message.content

    messages.append({'role':'assistant','content':reply})

    print(reply)