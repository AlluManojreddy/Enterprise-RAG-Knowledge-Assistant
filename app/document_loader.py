# Import TextLoader
from langchain.document_loaders import TextLoader

# Function to load text file
def load_document(path):

    # Create loader
    loader = TextLoader(path)

    # Load document
    documents = loader.load()

    # Return documents
    return documents