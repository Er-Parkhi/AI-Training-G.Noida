import os
from pathlib import Path 
from pydantic import SecretStr
from langchain_openai import AzureOpenAIEmbeddings
from config.settings import AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_API_KEY, AZURE_OPENAI_EMBEDDING_DEPLOYMENT, AZURE_OPENAI_API_VERSION
from langchain_community.document_loaders import TextLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_community.vectorstores import FAISS 

BASE_DIR = Path(__file__).resolve().parent.parent 
DOCUMENT_PATH = BASE_DIR / "data" /"hr_policy.txt"
VECTOR_PATH = BASE_DIR / "vector_store"

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

def get_embeddings():
    return AzureOpenAIEmbeddings(
        azure_endpoint=AZURE_OPENAI_ENDPOINT,
        api_key=SecretStr(AZURE_OPENAI_API_KEY),
        api_version=AZURE_OPENAI_API_VERSION,
        azure_deployment=AZURE_OPENAI_EMBEDDING_DEPLOYMENT,
    )

def create_vector_store():
    # step1: load document
    loader = TextLoader(
        str(DOCUMENT_PATH),
        encoding="utf-8",
        
    )
    documents =loader.load()

    #2. split document
    splitter =RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap = 50
    )

    chunks = splitter.split_documents(documents)

    # 3. Generate embeddings
    embeddings = get_embeddings()

    #4. create faiss index

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )




    # 5. save index
    vector_store.save_local(str(VECTOR_PATH))

    return{
        "message": "Vector Store created",
        "total_chunks": len(chunks),

    }