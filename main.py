import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from call_function import call_function


def main():

    if len(sys.argv)<2:
        print("I need a prompt")
        sys.exit(1)

    prompt = sys.argv[1]

    verbose_flag = False
    if len(sys.argv)>2 and sys.argv[2]=="--verbose":
        verbose_flag=True

    system_prompt = """
        You are a helpful AI coding agent.

        When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

        - List files and directories.
        - Read the content of the file.
        - Write to a file(create or update).
        - Run a python file with optional arguments.

        When the user asks about code prpject - they are referring to the working directory. So 
        you should typically startb by looking at the projects files and figuring out how to run the project 
        and how to run the tests. You always have to run the project and actual tests to verify that behavious is working.
        All paths you provide should be relative to the working directory. 
        You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
    """

    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)])
    ]

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_write_file,
            schema_run_python_file],
    )
        
    load_dotenv()
    api_key = os.environ.get('GEMINI_API_KEY')

    client = genai.Client(api_key=api_key)

    max_iters = 20

    for i in range(0, max_iters):

        response = client.models.generate_content(
            model="gemini-2.5-flash-lite", 
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=system_prompt
            )
        )


        if response is None or response.usage_metadata is None:
            print("Response is Malformed")
            return
        
            
        if verbose_flag:
            print(f"User prompt: {prompt}")
            print(f"Prompt Token Count: {response.usage_metadata.prompt_token_count}")
            print(f"Response Token Count: {response.usage_metadata.candidates_token_count}")


        if response.candidates:
            for candidate in response.candidates:
                if candidate is None or candidate.content is None:
                    continue
                messages.append(candidate.content)

        if response.function_calls:
            for function_call_part in response.function_calls:
                result = call_function(function_call_part, verbose_flag)
                messages.append(result)
        else:
            print(response.text)
            return



# print(get_file_content("calculator","main.py"))

main()