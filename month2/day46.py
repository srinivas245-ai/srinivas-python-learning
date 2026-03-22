from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

#step1: Load document
loader = TextLoader('sample.txt')
documents = loader.load()

#step2: split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 20
)

chunks = splitter.split_documents(documents)

#step3: Create embeddings and store in ChromaDB
embeddings = OpenAIEmbeddings()
vectorstore = Chroma.from_documents(chunks,embeddings)

#step4: Create retriever
retriever = vectorstore.as_retriever()

#step5: Create prompt template
prompt = ChatPromptTemplate.from_template("""
Answer the question based only on the following context: {context}
Question: {question}
""")

#step 6: create model and output parser
model = ChatOpenAI(model="gpt-4o-mini")
output_parser = StrOutputParser()

#step7: Build RAG chain
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {'context': retriever | format_docs, 'question':RunnablePassthrough()}
    | prompt
    | model
    | output_parser
)

question1  = 'what is srinivas learning'
answer1 = rag_chain.invoke(question1)

print('question1',question1)
print('answer1',answer1)
print('---')

question2 = 'what is srinivas attitude towards learning?'
answer2 = rag_chain.invoke(question2)
print('question2',question2)
print('answer2',answer2)
