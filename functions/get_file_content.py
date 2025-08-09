import os
from config import MAX_FILE_READ_SIZE

def get_file_content(working_directory, file_path):
    try:
        working_directory_abs = os.path.abspath(working_directory)
        full_file_path = os.path.abspath(os.path.join(working_directory, file_path))

        if not full_file_path.startswith(working_directory_abs):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(full_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(full_file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        if len(content) > MAX_FILE_READ_SIZE:
            content = content[:MAX_FILE_READ_SIZE] + f'\n[...File "{file_path}" truncated at {MAX_FILE_READ_SIZE} characters]'

        return content

    except Exception as e:
        return f"Error: {str(e)}"