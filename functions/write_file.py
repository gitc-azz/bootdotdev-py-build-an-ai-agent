import os

from functions.get_files_info import validate_path


def write_file(working_directory: str, file_path: str, content: str) -> str:
    path_or_err, ok = validate_path(working_directory, file_path)
    if not ok:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    path = path_or_err
    if os.path.isdir(path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
    except Exception as e:
        return f'Error: makedirs failed: {e}'
    try:
        with open(path, "w") as f:
            f.write(content)
    except Exception as e:
        return f'Error: Failed to open/write "{path}" unknown reason'
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

