from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

# Load the text file
loader = TextLoader('sample.txt')
documents = loader.load()

print("Number of documents loaded:",len(documents))
print("Content of documents:")
print(documents[0].page_content)
print("---")

# Split the document into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

chunks = splitter.split_documents(documents)

print("Number of chunks after splitting:",len(chunks))
print("First chunk:")
print(chunks[0].page_content)
print("Second chunk:")
print(chunks[1].page_content)



