import os
import subprocess

from functions.get_files_info import validate_path


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        path, ok = validate_path(working_directory, file_path)
        if not ok:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", path]
        if args is not None:
            command.extend(args)
        completedProcess = subprocess.run(
            command, cwd=working_directory, capture_output=True, text=True, timeout=30
        )
        ret = ""
        if completedProcess.returncode != 0:
            ret += f"Process exited with code {completedProcess.returncode}\n"
        if len(completedProcess.stdout) == 0 and len(completedProcess.stderr) == 0:
            ret += "No output produced\n"
        elif len(completedProcess.stdout) != 0:
            ret += f"STDOUT: {completedProcess.stdout}\n"
        elif len(completedProcess.stderr) != 0:
            ret += f"STDERR: {completedProcess.stderr}\n"
        return ret
    except Exception as e:
        return f"Error: executing Python file: {e}"
