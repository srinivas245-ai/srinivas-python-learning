from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model='gpt-4o-mini')

prompt = ChatPromptTemplate.from_messages([
    ('system',"you are career adivisor to pantulu gaaru. Answer only related to python learning, becoming AI engineering, steps to improve skills. If any questions which are not related simply say. 'sorry iam not built for helping that types queries"),
    ('user','My name is {name}. I have been working as {current_role} for {years} years. Give me 3 step plan to become a {target_role}'),
    ('user','My name is {other_name}, i want to become {occupation}, which {course} i need to learn to become to that dream job')
]
)

chain = prompt | model

response = chain.invoke({
    "name":"pantulu gaaru",
    "current_role":"Angular Developer",
    "years":"7",
    "target_role":"AI integration Engineer",
     'other_name':'other name i have',
    'occupation':'mechanical engineer',
    'course':'mechanic engineer IIM course'
})


# newResponse = chain.invoke({
#     'other_name':'other name i have',
#     'occupation':'mechanical engineer',
#     'course':'mechanic engineer IIM course'
# })

print(response.content)
# print(newResponse.content)