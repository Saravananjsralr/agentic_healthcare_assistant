import os
import pickle

# Try multiple import paths for OpenAIEmbeddings to support different langchain versions
try:
    from langchain.embeddings.openai import OpenAIEmbeddings
except Exception:
    try:
        from langchain.embeddings import OpenAIEmbeddings
    except Exception:
        OpenAIEmbeddings = None

#from langchain.embeddings.huggingface import HuggingFaceEmbeddings
from langchain_community.embeddings.huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, TextLoader

class RagRetriever:
    def __init__(self, memory_db_dir, vector_store_dir="vector_store/"):
        self.db_dir = memory_db_dir
        self.vector_store_dir = vector_store_dir
        # ensure directory exists
        os.makedirs(self.vector_store_dir, exist_ok=True)
        # use explicit filename with extension
        self.index_file = os.path.join(self.vector_store_dir, "faiss_index.pkl")
        # prefer OpenAI embeddings when available, otherwise fall back to HuggingFace
        if OpenAIEmbeddings is not None:
            try:
                self.embeddings = OpenAIEmbeddings()
            except Exception:
                # if construction fails (e.g., missing API key), fall back
                self.embeddings = HuggingFaceEmbeddings()
        else:
            self.embeddings = HuggingFaceEmbeddings()
        self.vectorstore = None
        self._load_or_create_index()

    def _load_or_create_index(self):
        if os.path.exists(self.index_file):
            with open(self.index_file, "rb") as f:
                self.vectorstore = pickle.load(f)
        else:
            documents = []
            for fname in os.listdir(self.db_dir):
                if fname.endswith('.pdf'):
                    loader = PyPDFLoader(os.path.join(self.db_dir, fname))
                    documents.extend(loader.load())
                elif fname.endswith('.txt'):
                    loader = TextLoader(os.path.join(self.db_dir, fname))
                    documents.extend(loader.load())
            splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
            chunks = [chunk for doc in documents for chunk in splitter.split_text(doc.page_content)]
            if chunks:
                self.vectorstore = FAISS.from_texts(chunks, self.embeddings)
                with open(self.index_file, "wb") as f:
                    pickle.dump(self.vectorstore, f)

    def retrieve(self, query):
        if not self.vectorstore:
            return "No knowledge base loaded."
        docs = self.vectorstore.similarity_search(query, k=4)
        return "\n".join(doc.page_content for doc in docs)
