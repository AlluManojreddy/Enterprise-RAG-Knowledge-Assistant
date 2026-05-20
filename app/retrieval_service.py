# Import FAISS
from langchain.vectorstores import FAISS

# Function for similarity search
def similarity_search(db, query):

    # Search similar chunks
    docs = db.similarity_search(query)

    # Return results
    return docs