import os
import subprocess
import sys
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = [sys.executable, target_file]
        if args:
            command.extend(args)

        process = subprocess.run(
            command,
            capture_output=True,
            text=True,
            cwd=working_dir_abs,
            timeout=30,
        )

        stdout = process.stdout or ""
        stderr = process.stderr or ""
        result = f"STDOUT:\n{stdout}\nSTDERR:\n{stderr}"
        if process.returncode != 0:
            return f"{result}\nProcess exited with return code {process.returncode}"
        return result
    except Exception as e:
        return f"Error: {e}"

# functions/run_python_file.py

run_python_file_schema = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file relative to the working directory and returns its standard output and standard error",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the script",
            ),
        },
        required=["file_path"], # Do NOT require 'args' since it's optional
    ),
)