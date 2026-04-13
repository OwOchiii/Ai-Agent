from google.genai import types

# Import both the executable functions and their schema definitions
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, get_file_content_schema
from functions.run_python_file import run_python_file, run_python_file_schema
from functions.write_file import write_file, write_file_schema

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        get_file_content_schema,
        run_python_file_schema,
        write_file_schema
    ],
)


def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f"Calling function: {function_call.name}")

    # Map the tool names to the ACTUAL PYTHON FUNCTIONS, not the schemas
    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    function_name = function_call.name or ""

    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"] = "./calculator"

    # Now this will successfully call the real Python function
    function_result = function_map[function_name](**args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )
