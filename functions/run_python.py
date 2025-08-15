import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory, optionally passing in command-line arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to run, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of arguments to pass to the Python script.",
            ),
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    try:
        # Resolve absolute paths
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

        # 1. Check if file_path is within working_directory
        if not abs_file_path.startswith(abs_working_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # 2. Check if the file exists
        if not os.path.isfile(abs_file_path):
            return f'Error: File "{file_path}" not found.'

        # 3. Check that the file is a .py file
        if not abs_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'

        # 4. Run the file with subprocess
        completed_process = subprocess.run(
            ["python", abs_file_path] + args,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=abs_working_dir,
            timeout=30,
            text=True  # to get string output
        )

        output = ""
        if completed_process.stdout:
            output += f"STDOUT:\n{completed_process.stdout}"
        if completed_process.stderr:
            if output:
                output += "\n"
            output += f"STDERR:\n{completed_process.stderr}"
        if completed_process.returncode != 0:
            output += f"\nProcess exited with code {completed_process.returncode}"
        if not output.strip():
            return "No output produced."

        return output.strip()

    except Exception as e:
        return f"Error: executing Python file: {e}"