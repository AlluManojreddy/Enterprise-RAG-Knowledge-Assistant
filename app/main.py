# Import FastAPI
from fastapi import FastAPI

# Import routes
from routes import router

# Create FastAPI app
app = FastAPI(
    title="Enterprise RAG Knowledge Assistant"
)

# Include routes
app.include_router(router)