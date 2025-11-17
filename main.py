from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI
from pydantic import BaseModel
import json
import os

class QueryRequest(BaseModel):
    user_input: str
    json_data: str

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))  # Set your API key as environment variable

@app.post("/")
async def process_query(request: QueryRequest):
    try:
        # Parse the JSON data
        json_data = json.loads(request.json_data)
        
        # Format the prompt for OpenAI
        prompt = f"""
        Answer the following question based on the JSON data provided:
        
        Question: {request.user_input}
        
        JSON Data: {json.dumps(json_data, indent=2)}
        
        Please provide a concise and accurate answer based solely on the information in the JSON data.
        """
        
        # Send to OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that answers questions about data."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=2048
        )
        
        # Extract the answer from OpenAI's response
        answer = response.choices[0].message.content
        
        return {"response": answer}
    
    except json.JSONDecodeError:
        return {"response": "Error: Invalid JSON data provided"}
    except Exception as e:
        print(f"Error: {str(e)}")
        return {"response": f"Error processing your request: {str(e)}"}