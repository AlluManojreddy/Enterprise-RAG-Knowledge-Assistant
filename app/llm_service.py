# Import OpenAI
from openai import OpenAI

# Create client
client = OpenAI()

# Function to generate response
def generate_response(query):

    # Call GPT model
    response = client.chat.completions.create(

        # Model name
        model="gpt-4",

        # Messages
        messages=[
            {
                "role": "user",
                "content": query
            }
        ]
    )

    # Return response
    return response.choices[0].message.content