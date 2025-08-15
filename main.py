import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python import schema_run_python_file
from functions.write_file import schema_write_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file
    ]
)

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

    response = client.models.generate_content(model='gemini-2.0-flash-001', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))
    
    function_calls = response.function_calls

    if function_calls:
        for function_call_part in function_calls:
            print(f"Calling function: {function_call_part.name}({function_call_part.args})")

            if function_call_part.name == "get_files_info":
                from functions.get_files_info import get_files_info
                args = function_call_part.args
                directory = args.get("directory", ".")
                working_directory = os.getcwd()
                result = get_files_info(working_directory, directory)
                print("Function result:")
                print(result)
    else:
        print(response.text)

    if verbose:
        prompt_tokens = response.usage_metadata.prompt_token_count
        response_tokens = response.usage_metadata.candidates_token_count
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")
    
if __name__ == "__main__":

    main()
