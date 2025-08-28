# Python code showing how to build a dynamic prompt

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

Suggest 2-4 activities that match my mood and context. 
"""
    return system_prompt + "\n" + user_prompt


# Example usage
print(build_prompt("stressed", "evening", "home"))
