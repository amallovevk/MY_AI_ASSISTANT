from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import CharacterTextSplitter
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings

vector_db = None

def load_pdf(file_path):
    global vector_db

    loader = PyPDFLoader(file_path)
    documents = loader.load()

    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = splitter.split_documents(documents)

    embeddings = OpenAIEmbeddings()
    vector_db = FAISS.from_documents(docs, embeddings)

def query_pdf(query):
    if vector_db is None:
        return "No document loaded."

    docs = vector_db.similarity_search(query)
    return docs[0].page_content