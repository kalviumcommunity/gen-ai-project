import os
import json
from typing import List, Dict, Any, Optional, Literal
import requests
from textblob import TextBlob

class FreeTimeGPT:
    """
    FreeTimeGPT: A mood-aware AI assistant that suggests activities based on emotional state.
    """
    
    def __init__(self, 
                 openai_api_key: str = None, 
                 gemini_api_key: str = None,
                 model_provider: Literal["openai", "gemini"] = "openai"):
        """
        Initialize the FreeTimeGPT model.
        
        Args:
            openai_api_key: OpenAI API key (can be set via OPENAI_API_KEY environment variable)
            gemini_api_key: Google Gemini API key (can be set via GEMINI_API_KEY environment variable)
            model_provider: Which AI model provider to use ("openai" or "gemini")
        """
        self.model_provider = model_provider
        
        # Set up OpenAI
        self.openai_api_key = openai_api_key or os.environ.get("OPENAI_API_KEY")
        
        # Set up Gemini
        self.gemini_api_key = gemini_api_key or os.environ.get("GEMINI_API_KEY")
        self.gemini_model = "gemini-2.0-flash"  # Can be changed to other Gemini models
        
        # Validate API keys based on selected provider
        if self.model_provider == "openai" and not self.openai_api_key:
            raise ValueError("OpenAI API key is required when using OpenAI. Set it via the openai_api_key parameter or OPENAI_API_KEY environment variable.")
        elif self.model_provider == "gemini" and not self.gemini_api_key:
            raise ValueError("Gemini API key is required when using Gemini. Set it via the gemini_api_key parameter or GEMINI_API_KEY environment variable.")
        
        # Activity categories
        self.activity_types = [
            "creative", "physical", "relaxing", "intellectual", 
            "social", "productive", "mindful", "entertaining"
        ]
    
    def detect_mood(self, user_input: str) -> str:
        """
        Detect the user's mood from their input using TextBlob sentiment analysis.
        
        Args:
            user_input: The user's text input
            
        Returns:
            A string representing the detected mood
        """
        # Simple sentiment analysis with TextBlob
        analysis = TextBlob(user_input)
        polarity = analysis.sentiment.polarity
        subjectivity = analysis.sentiment.subjectivity
        
        # Map sentiment to mood categories
        if "bored" in user_input.lower() or "boring" in user_input.lower():
            return "bored"
        elif "anxious" in user_input.lower() or "anxiety" in user_input.lower() or "stressed" in user_input.lower():
            return "anxious"
        elif "tired" in user_input.lower() or "exhausted" in user_input.lower():
            return "tired"
        elif polarity > 0.5:
            return "excited"
        elif polarity > 0.2:
            return "happy"
        elif polarity < -0.5:
            return "sad"
        elif polarity < -0.2:
            return "frustrated"
        else:
            return "neutral"
    
    def select_activity_type(self, mood: str) -> str:
        """
        Select an appropriate activity type based on the detected mood.
        
        Args:
            mood: The detected mood
            
        Returns:
            An activity type suitable for the mood
        """
        # Map moods to appropriate activity types
        mood_to_activity = {
            "bored": ["creative", "entertaining", "physical", "social"],
            "anxious": ["relaxing", "mindful", "physical"],
            "tired": ["relaxing", "entertaining", "mindful"],
            "excited": ["physical", "social", "creative"],
            "happy": ["social", "creative", "productive"],
            "sad": ["relaxing", "mindful", "entertaining"],
            "frustrated": ["physical", "creative", "mindful"],
            "neutral": self.activity_types
        }
        
        # Get suitable activity types for the mood
        suitable_types = mood_to_activity.get(mood, self.activity_types)
        
        # For simplicity, return the first suitable activity type
        # In a more advanced implementation, you could randomize or personalize this selection
        return suitable_types[0]
    
    def generate_suggestions(self, mood: str, activity_type: str, count: int = 2) -> List[Dict[str, str]]:
        """
        Generate activity suggestions using either OpenAI's GPT or Google's Gemini model.
        
        Args:
            mood: The detected mood
            activity_type: The selected activity type
            count: Number of suggestions to generate
            
        Returns:
            A list of activity suggestions with title and description
        """
        # Construct the prompt for the AI model
        prompt = f"""
        Generate {count} {activity_type} activities for someone who is feeling {mood}.
        Each activity should have a title and a brief description.
        Format the response as a JSON array with objects containing 'title' and 'description' fields.
        """
        
        if self.model_provider == "openai":
            return self._generate_with_openai(prompt, mood, activity_type)
        else:  # gemini
            return self._generate_with_gemini(prompt, mood, activity_type)
    
    def _generate_with_openai(self, prompt: str, mood: str, activity_type: str) -> List[Dict[str, str]]:
        """Generate suggestions using OpenAI's API"""
        try:
            # Call OpenAI API
            response = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.openai_api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": "gpt-4",
                    "messages": [
                        {"role": "system", "content": "You are FreeTimeGPT, an assistant that suggests activities based on mood."},
                        {"role": "user", "content": prompt}
                    ],
                    "temperature": 0.7,
                    "max_tokens": 500
                }
            )
            
            # Parse the response
            result = response.json()
            content = result["choices"][0]["message"]["content"]
            
            # Extract JSON from the response
            suggestions_text = content
            if "```json" in content:
                suggestions_text = content.split("```json")[1].split("```")[0].strip()
            elif "```" in content:
                suggestions_text = content.split("```")[1].split("```")[0].strip()
                
            suggestions = json.loads(suggestions_text)
            return suggestions
        except Exception as e:
            print(f"Error with OpenAI API: {e}")
            return self._fallback_suggestions(mood, activity_type)
    
    def _generate_with_gemini(self, prompt: str, mood: str, activity_type: str) -> List[Dict[str, str]]:
        """Generate suggestions using Google's Gemini API"""
        try:
            # Call Gemini API
            response = requests.post(
                f"https://generativelanguage.googleapis.com/v1beta/models/{self.gemini_model}:generateContent",
                headers={
                    "Content-Type": "application/json",
                    "X-goog-api-key": self.gemini_api_key
                },
                json={
                    "contents": [
                        {
                            "parts": [
                                {
                                    "text": f"You are FreeTimeGPT, an assistant that suggests activities based on mood. {prompt}"
                                }
                            ]
                        }
                    ]
                }
            )
            
            # Parse the response
            result = response.json()
            
            # Extract content from Gemini response
            if "candidates" in result and len(result["candidates"]) > 0:
                content = result["candidates"][0]["content"]["parts"][0]["text"]
                
                # Extract JSON from the response
                suggestions_text = content
                if "```json" in content:
                    suggestions_text = content.split("```json")[1].split("```")[0].strip()
                elif "```" in content:
                    suggestions_text = content.split("```")[1].split("```")[0].strip()
                    
                suggestions = json.loads(suggestions_text)
                return suggestions
            else:
                print("No candidates in Gemini response")
                return self._fallback_suggestions(mood, activity_type)
                
        except Exception as e:
            print(f"Error with Gemini API: {e}")
            return self._fallback_suggestions(mood, activity_type)
    
    def _fallback_suggestions(self, mood: str, activity_type: str) -> List[Dict[str, str]]:
        """Provide fallback suggestions if API calls fail"""
        return [
            {
                "title": f"Simple {activity_type} activity",
                "description": f"A basic {activity_type} activity suitable for when you're feeling {mood}."
            },
            {
                "title": f"Another {activity_type} idea",
                "description": f"An alternative {activity_type} activity to try when you're {mood}."
            }
        ]
    
    def generate_affirmation(self, mood: str) -> str:
        """
        Generate a supportive affirmation based on the user's mood.
        
        Args:
            mood: The detected mood
            
        Returns:
            A supportive affirmation
        """
        affirmations = {
            "bored": "Free time is a gift — use it to explore something new.",
            "anxious": "Take a deep breath. You're doing better than you think.",
            "tired": "Rest is productive too. Be kind to yourself.",
            "excited": "Channel that energy into something meaningful!",
            "happy": "Happiness multiplies when shared with activities you love.",
            "sad": "It's okay to feel down. Small positive actions can help lift your spirits.",
            "frustrated": "Every obstacle is an opportunity to learn something valuable.",
            "neutral": "This moment is full of possibilities — what will you choose?"
        }
        
        return affirmations.get(mood, "Every moment is a chance to try something new.")
    
    def get_response(self, user_input: str) -> Dict[str, Any]:
        """
        Process user input and generate a complete response with suggestions.
        
        Args:
            user_input: The user's text input
            
        Returns:
            A dictionary containing mood, activity_type, suggestions, and affirmation
        """
        # Detect mood from user input
        mood = self.detect_mood(user_input)
        
        # Select appropriate activity type
        activity_type = self.select_activity_type(mood)
        
        # Generate activity suggestions
        suggestions = self.generate_suggestions(mood, activity_type)
        
        # Generate affirmation
        affirmation = self.generate_affirmation(mood)
        
        # Construct the complete response
        response = {
            "mood": mood,
            "activity_type": activity_type,
            "suggestions": suggestions,
            "affirmation": affirmation
        }
        
        return response


# Example usage
if __name__ == "__main__":
    import argparse
    
    # Set up command line arguments
    parser = argparse.ArgumentParser(description="FreeTimeGPT: Mood-aware activity suggestions")
    parser.add_argument("--provider", type=str, choices=["openai", "gemini"], default="openai",
                        help="AI model provider to use (openai or gemini)")
    parser.add_argument("--openai-key", type=str, help="OpenAI API key (if not set in environment)")
    parser.add_argument("--gemini-key", type=str, help="Google Gemini API key (if not set in environment)")
    args = parser.parse_args()
    
    # Get API keys from arguments or environment variables
    openai_key = args.openai_key or os.environ.get("OPENAI_API_KEY")
    gemini_key = args.gemini_key or os.environ.get("GEMINI_API_KEY")
    
    # Initialize the model with the selected provider
    try:
        model = FreeTimeGPT(
            openai_api_key=openai_key,
            gemini_api_key=gemini_key,
            model_provider=args.provider
        )
        
        print(f"Using {args.provider.upper()} as the AI model provider")
        
        # Example user inputs
        test_inputs = [
            "I'm feeling really bored today and don't know what to do",
            "I'm anxious about my upcoming presentation",
            "I'm excited about the weekend!",
            "I'm tired after a long day at work"
        ]
        
        # Process each input and print the response
        for input_text in test_inputs:
            print(f"\nUser input: {input_text}")
            response = model.get_response(input_text)
            print(json.dumps(response, indent=2))
            
    except ValueError as e:
        print(f"Error: {e}")
        if args.provider == "openai":
            print("Please set your OpenAI API key using --openai-key or the OPENAI_API_KEY environment variable")
        else:
            print("Please set your Gemini API key using --gemini-key or the GEMINI_API_KEY environment variable")