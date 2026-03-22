from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
load_dotenv()


loader  = TextLoader('mygoals.txt')
documents = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 20
)

chunks = splitter.split_documents(documents)

embeddings = OpenAIEmbeddings()
vectorStore = Chroma.from_documents(chunks,embeddings)

query = 'what pantulu is trying to learn'

result = vectorStore.similarity_search(query,k=2)

print('query which i asked to vector store not AI bot')
print('--------------------------------')
print('result from vector store for my query')
for index,item in enumerate(result):
    print(f'result-{index}',item.page_content)