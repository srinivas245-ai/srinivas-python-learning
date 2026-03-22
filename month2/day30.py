from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")

prompt = ChatPromptTemplate.from_messages([
    ("system","You are a helpful assistant."),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human","{input}")
])

chain = prompt | model

chat_history = []
def chat(user_input):
    response = chain.invoke({
        "input":user_input,
        "chat_history": chat_history
    })
    chat_history.append(HumanMessage(content=user_input))
    chat_history.append(AIMessage(content=response.content))
    return response.content

print(chat('Hi my name is pantulu gaaru and i am learning AI'))
print(chat('What is my name?'))
print(chat('what i am learning'))
