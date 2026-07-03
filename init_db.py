from utils.chroma_utils import create_db

with open("portfolio_data/portfolio.txt", "r", encoding="utf-8") as f:
    texts = f.read().split("\n\n")

create_db(texts)
print("ChromaDB created successfully")