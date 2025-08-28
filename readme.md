# 🧠 FreeTimeGPT

**FreeTimeGPT** is a mood-aware, AI-powered assistant that helps users discover meaningful, fun, or calming activities when they have free time — based on their current emotional state. Whether you're bored, anxious, excited, or just curious, FreeTimeGPT offers structured, actionable ideas to elevate your day.

---

## 🚀 Features

- 🎭 **Mood Detection**: Accepts user input or detects mood automatically using sentiment analysis.
- 📝 **Personalized Activity Suggestions**: Creative and structured ideas tailored to your emotional state.
- 🧘 **Wellness & Productivity Boosts**: Get motivated, calm, or inspired — based on your needs.
- 🔁 **"Surprise Me" Mode**: Random fun activities when you just want to do *something*.
- ❤️ **Save Favorites**: Bookmark ideas to revisit when needed.
- 📈 **Mood History Tracking**: See how your mood and choices evolve over time.
- 🔗 **Function Calling Support**: Integrates with tools like YouTube or Spotify for media-based activities.
- 📚 **RAG-Enhanced Knowledge**: Retrieves contextual data from curated sources (e.g., blogs, prompts, wellness articles) to enhance suggestions.

---

## 🧑‍💻 How It Works

1. **User Input**: Text describing mood or state (e.g., "I'm feeling lazy and bored.")
2. **Sentiment Analysis** (optional): Automatically infer mood if not explicitly provided.
3. **System Prompt**: Guides the AI with behavioral rules and response structure.
4. **Function Calling**: Fetches relevant videos, playlists, or resources based on mood.
5. **Structured JSON Output**: AI responds with structured suggestions, activity type, and affirmation.
6. **RAG Layer**: Retrieves enhanced ideas from a custom knowledge base.
7. **UI / API**: Render suggestions in a web or mobile interface.

---

## 🧱 Tech Stack

| Layer          | Tool / Library             |
|----------------|----------------------------|
| GenAI Model    | OpenAI GPT-4 / Claude / Mistral |
| Sentiment Detection | TextBlob / HuggingFace Transformers |
| RAG            | LangChain / LlamaIndex + ChromaDB / FAISS |
| Backend        | Python / FastAPI / Flask |
| Frontend (optional) | React / Next.js / Tailwind |
| Storage        | Firebase / MongoDB (mood history, favorites) |
| APIs           | YouTube, Spotify, Journaling APIs (optional) |

---

## 📦 Example Output

```json
{
  "mood": "bored",
  "activity_type": "creative",
  "suggestions": [
    {
      "title": "Start a photo journal",
      "description": "Take a picture of something interesting around you and write a caption or memory."
    },
    {
      "title": "Quick kitchen experiment",
      "description": "Combine 3 random ingredients and invent your own snack."
    }
  ],
  "affirmation": "Free time is a gift — use it to explore something new."
}




## zero shot prompt 

Prompt:
"You are a career counselor. Suggest three suitable career paths for a first-year Computer Science student who is interested in Artificial Intelligence, enjoys problem-solving, and wants to work on impactful projects in the future."



You are FreeTimeGPT, a mood-aware assistant that helps users discover meaningful, fun, or calming activities 
when they have free time. 


## one shot prompt 
Your task:  
- Detect or confirm the user’s mood from their input.  
- Suggest 2–4 realistic and creative activities (each with a title and short description).  
- Categorize the activities under an activity_type (creative, relaxing, physical, social, learning, random).  
- End with a short motivational affirmation.  
- Always return the response in valid JSON format with keys: mood, activity_type, suggestions, affirmation.  

Example:  

User: "I feel stressed and tired after studying."  
Response:  
{
  "mood": "stressed",
  "activity_type": "relaxing",
  "suggestions": [
    {
      "title": "Short meditation",
      "description": "Spend 5 minutes focusing on your breath to calm your mind."
    },
    {
      "title": "Stretch break",
      "description": "Do a quick stretching routine to release physical tension."
    }
  ],
  "affirmation": "Rest is productive — giving yourself time to recharge will make you stronger."
}  

Now, respond to the following user input:  
"I'm bored and want to do something fun indoors."
