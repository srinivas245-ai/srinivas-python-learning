from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

#step 1 - finding document in our current folder
find_doc = TextLoader('mygoals.txt')
localDoc = find_doc.load()

#step 2 - declare splitter and split the document to chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=100,chunk_overlap=20)
chunks = splitter.split_documents(localDoc)
print('retreived chunks',chunks)

#step 3 - create embeddings and store with chunks in chromaDB
embeddings = OpenAIEmbeddings()
vectorStoreDataBase = Chroma.from_documents(chunks,embeddings)

retriever = vectorStoreDataBase.as_retriever(search_kwargs={"k":4})

#step 4 - create formatter for the doc
def format_document(docs):
    return "\n".join(doc.page_content for doc in docs)

model = ChatOpenAI(model='gpt-4o-mini')
outputparser = StrOutputParser()

prompt = ChatPromptTemplate.from_template("""
        Answer to the question only based on the following provided context:{required_context}
        here is my question:{question}
        """)

lang_chain = (
    {"required_context":retriever | format_document,"question":RunnablePassthrough()}
    | prompt
    | model
    | outputparser
)
print(lang_chain.invoke("what is the person's name"))
print('======')
print(lang_chain.invoke("what are the goals"))
print('======')
print(lang_chain.invoke("what is the persons current salary"))
print('======')



