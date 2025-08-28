import os
import google.generativeai as genai

# 🔑 Configure Gemini API
genai.configure(api_key=os.getenv(""))

# Dynamic prompt builder
def build_prompt(user_mood, time_of_day, location):
    system_prompt = f"""
You are FreeTimeGPT, a mood-aware assistant. 
You adapt activity suggestions based on the user's emotional state, time of day, and context. 
Always reply in structured JSON with fields: mood, activity_type, suggestions[], affirmation.
"""
    
    user_prompt = f"""
My mood is: {user_mood}.
Current time: {time_of_day}.
Location: {location}.

Suggest 2–4 activities that match my mood and context.
"""
    return system_prompt + "\n" + user_prompt


def main():
    # 📝 User input
    user_mood = input("Enter your mood: ")
    time_of_day = input("Enter the current time (morning/afternoon/evening): ")
    location = input("Enter your location (home/outside/office/etc.): ")

    prompt = build_prompt(user_mood, time_of_day, location)

    # 🤖 Call Gemini API
    model = genai.GenerativeModel("gemini-2.0-flash")
    response = model.generate_content(prompt)

    # 🖨️ Print AI suggestion
    print("\n✨ FreeTimeGPT Suggestion ✨")
    print(response.text)

    # 📊 Log token usage
    if hasattr(response, "usage_metadata"):
        tokens_prompt = response.usage_metadata.prompt_token_count
        tokens_output = response.usage_metadata.candidates_token_count
        tokens_total = response.usage_metadata.total_token_count

        print("\n📊 Token Usage:")
        print(f"- Prompt tokens: {tokens_prompt}")
        print(f"- Response tokens: {tokens_output}")
        print(f"- Total tokens: {tokens_total}")
    else:
        print("\n⚠️ Token usage data not available for this call.")


if __name__ == "__main__":
    main()
