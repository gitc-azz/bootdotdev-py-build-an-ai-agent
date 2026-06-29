import os

from functions.get_files_info import validate_path

MAX_CHARS = 10000


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        ret = _get_file_content(working_directory, file_path)
    except Exception as e:
        return f"Error: {e}"

    return ret


def _get_file_content(working_directory: str, file_path: str) -> str:
    path_or_err, ok = validate_path(working_directory, file_path)
    if not ok:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(path_or_err):
        return f'Error: File not found or is not a regular file: "{path_or_err}"'

    f = open(path_or_err)
    ret = f.read(MAX_CHARS)

    if f.read(1):
        ret += f'[...File "{file_path}" truncated at {len(ret)} characters]'

    f.close()
    return ret
