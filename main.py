import os
import sys
from dotenv import load_dotenv
from google import genai


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    print("Hello from ai-agent!")

    if len(sys.argv) < 2:
        print("Error: No promt provided.")
        print("Usage: uv run main.py \"<your prompt here>\"")
        sys.exit(1)
    
    prompt = ' '.join(sys.argv[1:])

    response = client.models.generate_content(model='gemini-2.0-flash-001', contents=prompt)
    
    print(response.text)

    prompt_tokens = response.usage_metadata.prompt_token_count
    response_tokens = response.usage_metadata.candidates_token_count

    print(f"Prompt tokens: {prompt_tokens}")
    print(f"Response tokens: {response_tokens}")
    


if __name__ == "__main__":

    main()
