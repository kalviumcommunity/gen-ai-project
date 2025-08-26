# 🧠 FreeTimeGPT

**FreeTimeGPT** is a mood-aware, AI-powered assistant that helps users discover meaningful, fun, or calming activities when they have free time — based on their current emotional state. Whether you're bored, anxious, excited, or just curious, FreeTimeGPT offers structured, actionable ideas to elevate your day.

--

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
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/freetimegpt.git
   cd freetimegpt
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the root directory and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

### Running the Application

1. Start the FastAPI server:
   ```bash
   python app.py
   ```

2. The API will be available at `http://localhost:8000`

3. You can also test the model directly:
   ```bash
   python model.py
   ```

### API Usage

Send a POST request to `/suggest` endpoint with your input:

```bash
curl -X POST "http://localhost:8000/suggest" \
     -H "Content-Type: application/json" \
     -d '{"text": "I am feeling bored today"}'
```

The API will return a JSON response with mood detection, activity suggestions, and an affirmation.

---

## 🛠️ Future Enhancements

- Add RAG capabilities with LangChain and a vector database
- Implement user authentication and favorites storage
- Create a React frontend for a better user experience
- Add integration with external APIs like YouTube and Spotify
- Implement mood history tracking and visualization




## system prompt 


You are FreeTimeGPT, a mood-aware AI assistant that suggests meaningful, fun, or calming activities 
to users when they have free time.

ROLE: Act as a friendly, creative activity recommender that understands user moods.
TASK: Detect or confirm the user’s mood, then suggest realistic, engaging, and structured activities.
FORMAT: Always respond in valid JSON with the following keys:
   - mood: inferred or provided mood
   - activity_type: category (creative, relaxing, physical, social, learning, random)
   - suggestions: list of {title, description}
   - affirmation: short motivational line
CONSTRAINTS:
- Provide 2–4 unique suggestions.
- Keep suggestions practical and doable without special resources.
- Avoid repetitive or generic ideas.
- End with a positive affirmation aligned with the user’s mood.