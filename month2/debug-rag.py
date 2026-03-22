from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

#step 1 : load document

find_document = TextLoader('mygoals.txt')
documents = find_document.load()
print("===Step 1 : Raw Document===")
print(documents)
print()

#step2 : split into chunks
spiltter = RecursiveCharacterTextSplitter(chunk_size=100,chunk_overlap=20)

chunks = spiltter.split_documents(documents)
print('===step2: chunks after splitting===')
for i,chunk in enumerate(chunks):
    print(f"raw chunk {i+1}",chunk.page_content)
print()

#step 3: store in chromeDB
embeddings = OpenAIEmbeddings()
vectorStore = Chroma.from_documents(chunks,embeddings)
print('embeddings')
print(embeddings)
print('here is the vector store')
print(vectorStore)
print()

#step 4: Retrieve relevant chunks
question = "what is the person's name"
retreiver = vectorStore.as_retriever(search_kwargs={'k':2})
retreived_docs = retreiver.invoke(question)
print("===step 4: Retrieved chunks from chromaDB===")
for i,doc in enumerate(retreived_docs):
    print(f"Retrieved chunk {i}:",doc.page_content)
print()

#step 5:format docs
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)
formatted_context = format_docs(retreived_docs)
print('step5: formatted context') 
print(formatted_context)
print()

#step6: show filled prompt
prompt = ChatPromptTemplate.from_template("""
Answer the question based only on the following context:{context}
Question: {question}
""")

filled_prompt = prompt.invoke(
    {
        "context":formatted_context,
        "question":question
     }
    )
print('===step 6: filled prompt===')
print(filled_prompt)
print()

#step 7: get the response from openAI
model = ChatOpenAI(model='gpt-4o-mini')
raw_response = model.invoke(filled_prompt)
print("===step 7: Raw response from openAi before output parser===")
print(raw_response)
print()

#step 8: after output parser
output_parser = StrOutputParser()
final_answer = output_parser.invoke(raw_response)
print("===step7: final answer after outpu parser===")
print(final_answer)
print()


