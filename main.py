import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions
from functions.call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise ValueError("GEMINI_API_KEY environment variable not set")
client = genai.Client(api_key=api_key)


parser = argparse.ArgumentParser(description='Chatbot')
parser.add_argument("user_prompt",type=str, help= "User Prompt" )
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
for _ in range(20):
    # 1. Call the model
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        )
    )

    # 2. Append the model's candidate responses to the history
    if response.candidates:
        for candidate in response.candidates:
            if candidate.content:
                messages.append(candidate.content)

    # 3. Print usage information (optional, verbose)
    usage = response.usage_metadata
    if args.verbose and usage:
        print(f"Prompt tokens: {usage.prompt_token_count}")
        print(f"Response tokens: {usage.candidates_token_count}")

    function_calls = response.function_calls

    # 4. If there are no function calls, we are done! Break the loop.
    if not function_calls:
        print(response.text)
        break

    # 5. If there are function calls, process them
    function_results = []
    for function_call in function_calls:
        # call_function already handles checking verbose internally and printing
        function_call_result = call_function(function_call, verbose=args.verbose)

        if not function_call_result.parts:
            raise Exception("Function call returned no parts")

        first_part = function_call_result.parts[0]
        if first_part.function_response is None:
            raise Exception("Function call returned no function_response")

        if getattr(first_part.function_response, 'response', None) is None:
             raise Exception("Function call returned no response payload")

        function_results.append(first_part)

        if args.verbose:
            print(f"-> {first_part.function_response.response}")

    # 6. Append the tool responses and let the loop run again
    messages.append(types.Content(role="user", parts=function_results))

else:
    # If the for-loop completes without hitting 'break', it means it maxed out
    print("Agent stopped: Maximum loop iterations (20) reached without a final response.")
    exit(1)