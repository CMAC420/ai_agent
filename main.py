import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    print("Hello from ai-agent!")

    if len(sys.argv) < 2:
        print("Error: No promt provided.")
        print("Usage: uv run main.py \"<your prompt here>\"")
        sys.exit(1)

    verbose = '--verbose' in sys.argv
    args = [arg for arg in sys.argv[1:] if arg != '--verbose']
    prompt = ' '.join(args)

    if verbose:
        print(f"User prompt: {prompt}")

    messages = [
    types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]

    response = client.models.generate_content(model='gemini-2.0-flash-001', contents=messages)
    
    print(response.text)

    if verbose:
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
    
if __name__ == "__main__":

    main()
