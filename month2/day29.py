from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

#create  the AI model
model = ChatOpenAI(model='gpt-4o-mini')

#create a prompt template with variables
prompt = ChatPromptTemplate.from_messages([
    ('system','You are helpful career advisor for software engineers in India.'),
    ('user', 'I have {experience} years of experience in {current_skill}. How do i transistion to {target_role}?')
])

#connect prompt and model together
chain = prompt | model

#run the chain with actual values
response = chain.invoke({
    "experience":"7",
    "current_skill":"Angular and Javascript",
    "target_role":"AI Integration engineering"
})

print(response.content)