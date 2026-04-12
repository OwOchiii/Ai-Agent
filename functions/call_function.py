from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import get_file_content_schema
from functions.run_python_file import run_python_file_schema
from functions.write_file import write_file_schema

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, get_file_content_schema, run_python_file_schema, write_file_schema],
)

def call_function()