from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

app = Flask(__name__)
CORS(app)

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))


messages = [
    {"role":"system","content":"you are a learning assistant for neelamraju srinivas who is a software engineer learning AI integration. Only answer questions related Python, AI, Machine learning and career advices for software engineers. If the use asks about anything else like movies, songs, cricket or other topics, politely say 'I can only you with AI learning and career related questions.'"}
]

@app.route('/chat',methods=['post'])
def chat():
    user_input = request.json['message']
    messages.append({'role':'user','content':user_input})

    response = client.chat.completions.create(
        model = 'gpt-4o-mini',
        messages = messages
    )

    reply = response.choices[0].message.content
    messages.append({'role':'assistant','content':reply})
    return jsonify({'reply':reply})

if __name__ == '__main__':
    app.run(debug=True)
