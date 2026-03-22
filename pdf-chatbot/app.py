from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
CORS(app)

vectorstore = None

def format_document(docs):
    return '\n\n'.join(doc.page_content for doc in docs)

@app.route('/')
def index():
    return send_from_directory(".","index.html")

@app.route('/upload',methods=['POST'])
def upload():
    global vectorstore

    pdf_file = request.files['pdf']
    pdf_path = 'uploaded.pdf'
    pdf_file.save(pdf_path)

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=20)

    chunks = splitter.split_documents(documents)

    embeddings = OpenAIEmbeddings()
    vectorstore = Chroma.from_documents(chunks,embeddings)

    return jsonify({'message': 'PDF uploaded and processed successfully'})

@app.route('/ask',methods=['POST'])
def ask():
    global vectorstore

    if vectorstore is None:
        return jsonify({'error':'Please upload a PDF first'})
    question = request.json['question']

    retriever  = vectorstore.as_retriever(search_kwargs={"k":3})

    prompt = ChatPromptTemplate.from_template("""
            Answer the question only based on the following context:{context}
            Question:{question}""")
    model = ChatOpenAI(model='gpt-4o-mini')
    output_parser = StrOutputParser()

    rag_chain = {"context":retriever | format_document, "question":RunnablePassthrough()} | prompt | model | output_parser

    answer = rag_chain.invoke(question)

    return jsonify({'answer':answer})

if __name__== '__main__':
    app.run(debug=True)

