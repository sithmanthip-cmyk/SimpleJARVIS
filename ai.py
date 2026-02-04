
# ai.py (OpenAI GPT version)
import openai

# Replace with your API key
openai.api_key = ""

def get_ai_response(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response['choices'][0]['message']['content'].strip()
    except Exception as e:
        print("❌ GPT error:", e)
        return "I had trouble thinking. Please try again."
