import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = ".") -> str:

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if os.path.isdir(target_dir):
            output_str = ""
            for entry in os.scandir(target_dir):
                output_str += f"- {entry.path.split("/")[-1]}: file_size={os.path.getsize(entry)}"
                if entry.is_dir():
                    output_str += f" is_dir=True\n"
                elif entry.is_file():
                    output_str += f" is_dir=False\n"
            #return f'Success: "{directory}" is within the working directory'
            return output_str
        else:
            return f'Error: "{directory}" is not a directory'
    except Exception as e:
        return f"Error: {e}"
