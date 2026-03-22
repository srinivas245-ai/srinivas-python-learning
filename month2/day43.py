from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

#step 1: Load the document
loader = TextLoader('sample.txt')
documents = loader.load()

#step 2: initializing the splitter
splitter = RecursiveCharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap = 20
)

#step: split the documents
chunks = splitter.split_documents(documents)

#step 3: Create embeddings and store in ChromaDB
embeddings = OpenAIEmbeddings()
vectorstore = Chroma.from_documents(chunks,embeddings)

#step4: Search for relevant chunks
query = "what does srinivas want to learn"
results = vectorstore.similarity_search(query, k=3)

print('Query:',query)
print('---')
print("most relevant chunkfound:")
for i, result in enumerate(results):
    print(f"Result {i+1}:", result.page_content)