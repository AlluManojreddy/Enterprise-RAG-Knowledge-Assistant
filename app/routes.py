# Import APIRouter
from fastapi import APIRouter

# Import LLM function
from llm_service import generate_response

# Create router
router = APIRouter()

# Create endpoint
@router.get("/ask")

# Function to ask question
def ask_question(query: str):

    # Generate response
    response = generate_response(query)

    # Return response
    return {
        "response": response
    }