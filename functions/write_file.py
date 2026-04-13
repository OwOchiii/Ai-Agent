import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        target_parent = os.path.dirname(target_file)
        if target_parent:
            os.makedirs(target_parent, exist_ok=True)

        with open(target_file, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as exception:
        return f'Error: {exception}'

write_file_schema = types.FunctionDeclaration(
    name="write_file",
    description="Writes specified content to a file at a given path relative to the working directory, creating any necessary parent directories",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write content to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The string content to write into the file",
            ),
        },
        required=["file_path", "content"], # Make sure content is required!
    ),
)