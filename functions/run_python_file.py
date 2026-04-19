from ntpath import isfile
import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path:str, args=[]):
    abs_working_dir = os.path.abspath(working_directory)

    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: {file_path} is not in working directory'
    
    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" does not exist'
    
    if not file_path.endswith(".py"):
        return f'{file_path} is not a python file'

    try: 
        final_args=["python3", file_path]
        final_args.extend(args)
        output = subprocess.run(final_args,cwd=abs_working_dir, timeout=30, capture_output=True)
        print (f'Successfull output: {output}')
        return output
    except Exception as e:
        print(f'Error output: {e}')
        return f'Error executing python file: {e}'

    
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file with python3 interpreter. Accepts additional CLI args as an optional array.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to run, relative to the current directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An optional arrya of strings to be used as the CLI args for python file.",
                items=types.Schema(
                    type=types.Type.STRING
                )
            )
        },
    ),
)
