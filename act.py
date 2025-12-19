import os
from google import genai
from google.genai import types
import config

client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt, temperature=0.3):
    """Generate a response from Gemini API. """
    try:
        contents = [types.Content(role="user", parts=
        [types.Part.from_text(text=prompt)])]
        config_params = types.GenerateContentConfig(temperature=temperature)
        response = client.models.generate_content(
            model="gemini-2.0-flash", contents=contents, config=config_params)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"
    
def reinforcement_learning_activity():
    """Conducts the reinforcement learning activity."""
    print("\n=== REINFORCEMENT Learning ACTIVITY ===\n")
    prompt = input("Enter a prompt for the AI model (e.g., 'describe the Lion)  : ")
    initial_response = generate_response(prompt)
    print(f"\nInitial Response:\n{initial_response}\n")
    rating= int(input("Rate the response from 1 (poor) to 5 (excellent): "))
    feedback = input("Provide specific feedback for improvement: ")
    improved_response = f"{initial_response} (Improved with your feedback:{feedback})"
    print(f"\n Improved AI response: {improved_response}\n")
    print("\nReflection:")
    print("1. How did the model's response improve with feedback?")
    print("2. How does reinforcement learning help AI to improve its performance over time?")

def role_based_prompt_activity():
    """Conducts the role-based prompts activity."""
    print("\n === ROLE-BASED PROMPTS ACTIVITY === \n")

    category = input("Enter a category (e.g., 'math', 'science', 'history'): ")
    item = input(f"Enter an item related to {category} (e.g., 'Pythagorean theorem' for math): ")
    teacher_prompt = f"You are a teacher. Explain {item} in simple terms"
    expert_prompt = f"You are an expert in {category}. Provide an in-depth analysis of {item}."
    teacher_prompt = generate_response(teacher_prompt)
    expert_prompt = generate_response(expert_prompt)

    print(f"\n --- Teacher Explanation --- \n{teacher_prompt}\n")
    print(f"\n --- Expert Analysis --- \n{expert_prompt}\n")

    print("Reflection:")
    print("1. How did the responses differ based on the assigned roles?")
    print("2. How can role-based prompts enhance the quality of AI-generated content?")

def run_activities():
    """Runs the defined activities."""
    print("\n == AI Learning Activity ===")

    activity_choice = input("Which activity would you like to run? (1: Reinforcement Learning , 2  Role-Based prompts)")
    if activity_choice == '1':
        reinforcement_learning_activity()
    elif activity_choice == '2':
        role_based_prompt_activity()
    else:
        print("Invalid choice. Please select 1 or 2.")

if __name__ == "__main__":
    run_activities()

