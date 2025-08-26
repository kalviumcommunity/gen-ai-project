import os
from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional, Literal
from dotenv import load_dotenv

# Import our model
from model import FreeTimeGPT

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="FreeTimeGPT API",
    description="A mood-aware AI assistant that suggests activities based on emotional state",
    version="0.1.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get API keys from environment variables
openai_api_key = os.environ.get("OPENAI_API_KEY")
gemini_api_key = os.environ.get("GEMINI_API_KEY")

# Default model provider
default_provider = "openai"
if not openai_api_key and gemini_api_key:
    default_provider = "gemini"

# Initialize the model with the default provider
model = FreeTimeGPT(
    openai_api_key=openai_api_key,
    gemini_api_key=gemini_api_key,
    model_provider=default_provider
)

# Define request and response models
class UserInput(BaseModel):
    text: str
    model_provider: Optional[Literal["openai", "gemini"]] = None

class ActivitySuggestion(BaseModel):
    title: str
    description: str

class FreeTimeResponse(BaseModel):
    mood: str
    activity_type: str
    suggestions: List[ActivitySuggestion]
    affirmation: str
    model_provider: str

@app.post("/suggest", response_model=FreeTimeResponse)
async def get_suggestions(user_input: UserInput):
    """
    Get activity suggestions based on the user's input text.
    
    The API will:
    1. Detect the user's mood from their input
    2. Select an appropriate activity type
    3. Generate personalized activity suggestions
    4. Return a supportive affirmation
    
    You can optionally specify which AI model provider to use (openai or gemini).
    """
    try:
        # Create a model instance with the requested provider if specified
        current_model = model
        if user_input.model_provider:
            # Validate that we have the API key for the requested provider
            if user_input.model_provider == "openai" and not openai_api_key:
                raise ValueError("OpenAI API key is not configured")
            if user_input.model_provider == "gemini" and not gemini_api_key:
                raise ValueError("Gemini API key is not configured")
                
            # Create a new model instance with the requested provider
            current_model = FreeTimeGPT(
                openai_api_key=openai_api_key,
                gemini_api_key=gemini_api_key,
                model_provider=user_input.model_provider
            )
        
        # Process the user input with our model
        response = current_model.get_response(user_input.text)
        
        # Add the model provider to the response
        response["model_provider"] = current_model.model_provider
        
        return response
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

@app.get("/")
async def root():
    """
    Root endpoint that returns basic information about the API.
    """
    # Determine which AI providers are available
    available_providers = []
    if openai_api_key:
        available_providers.append("openai")
    if gemini_api_key:
        available_providers.append("gemini")
    
    return {
        "name": "FreeTimeGPT API",
        "description": "A mood-aware AI assistant that suggests activities based on emotional state",
        "default_provider": default_provider,
        "available_providers": available_providers,
        "endpoints": {
            "/suggest": "POST - Get activity suggestions based on user input",
            "/": "GET - This information"
        },
        "usage_example": {
            "request": {
                "text": "I'm feeling bored today",
                "model_provider": "gemini"  # Optional, defaults to the server's default provider
            }
        }
    }

if __name__ == "__main__":
    import uvicorn
    # Start the server
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)