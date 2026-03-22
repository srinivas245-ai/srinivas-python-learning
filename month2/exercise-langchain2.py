from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-4o-mini')

prompt = ChatPromptTemplate.from_messages([
    ('system','your are a python learning assistant'),
    MessagesPlaceholder(variable_name='conversation_list'),
    ('human','{user_message}')
])

chain =   prompt | model

conversation_list = []

def chat(user_input):
    response = chain.invoke({
        'user_message':user_input,
        'conversation_list':conversation_list
    })

    conversation_list.append(HumanMessage(content=user_input))
    conversation_list.append(AIMessage(content=response.content))

    return response.content

print(chat('hello my name is pantulu'))
print('-------')
print(chat('what is python'))
print('---------')
print(chat('can you explain that again to me and greet with my name'))