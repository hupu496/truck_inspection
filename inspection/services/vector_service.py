from langchain.vectorstores import Chroma
from langchain.embeddings.base import Embeddings
import chromadb


persist_directory = "./chroma_db"

vector_db = Chroma(
    collection_name="inspection",
    persist_directory=persist_directory,
)


def store_embedding(embedding, metadata):
    vector_db.add_embeddings(
        embeddings=[embedding],
        metadatas=[metadata],
        ids=[metadata["id"]],
    )


def search_embedding(query_embedding):
    results = vector_db.similarity_search_by_vector(query_embedding, k=1)
    return results