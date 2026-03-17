from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

#zero shot prompting 
zero_shot_response = client.chat.completions.create(
    model='gpt-4o-mini',
    messages = [
        {'role':'user','content':'Classify thie reviews as positive or negative: The product quality is amazing and delivery was fast'}
    ]
)

print("Zero shot result:")
print('zero_shot_response',zero_shot_response.choices[0].message.content)
print("---")

#few shot prompting
few_shot_response = client.chat.completions.create(
    model='gpt-4o-mini',
    messages = [
    {'role':'user','content':"""Classify reviews as POSITIVE or NEGATIVE. Reply with only one word.
     EXAMPLE 1: "The Product broke after one day" -> NEGATIVE
     EXAMPLE 2: "Excellent quality, very happy" -> POSITIVE
     EXAMPLE 3: "Waste of money" -> NEGATIVE

     Now classify this: "I didn't like even the product"
     """}
    ]
)

print("Few shot result:")
print('few_shot_prompts',few_shot_response.choices[0].message.content)

#chain of thought prompting
chain_response = client.chat.completions.create(
    model = 'gpt-4o-mini',
    messages = [
        {'role':'user','content':"""I have 7 years of experience as a frontend engineer earning 27 LPA.
         I want to become an AI integration engineer.
         Think step by step and tell me exactly what should i do in the next 6 months to reach 60 LPA."""
         }
    ]
)

print('Chain of thought result:')
print(chain_response.choices[0].message.content)