from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

def create_db(texts):
    embeddings = SentenceTransformerEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    db = Chroma.from_texts(
        texts=texts,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    db.persist()