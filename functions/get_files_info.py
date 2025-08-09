import os

def get_files_info(working_directory, directory="."):
    try: 
        full_path = os.path.abspath(os.path.join(working_directory, directory))
        working_directory_abs = os.path.abspath(working_directory)

        if not full_path.startswith(working_directory_abs):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'

        items = os.listdir(full_path)
        results = []
        for item in items:
            item_path = os.path.join(full_path, item)
            try:
                is_dir = os.path.isdir(item_path)
                file_size = os.path.getsize(item_path)
                results.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")
            except Exception as e:
                results.append(f"- {item}: Error: {str(e)}")

        return "\n".join(results)

    except Exception as e:
        return f"Error: {str(e)}"
    

