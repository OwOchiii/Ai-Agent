import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions


load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise ValueError("GEMINI_API_KEY environment variable not set")
client = genai.Client(api_key=api_key)
content = 'Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum'


parser = argparse.ArgumentParser(description='Chatbot')
parser.add_argument("user_prompt",type=str, help= "User Prompt" )
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
response = client.models.generate_content(
    model="gemini-2.5-flash", contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt)
)


usage = response.usage_metadata
if args.verbose:
    print(f"User prompt: {content}")
    print(f"Prompt tokens: {usage.prompt_token_count}")
    print(f"Response tokens: {usage.candidates_token_count}")
    print("Response:")
function_calls = response.function_calls

if function_calls:
    for function_call in function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")
else:
    print(response.text)