import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        if not os.path.isdir(directory):
            return f'Error: "{directory}" is not a directory'
        abs_wdir = os.path.abspath(working_directory)
        joined_path = os.path.join(abs_wdir, directory)
        normed_path = os.path.normpath(joined_path)
        is_valid_path = os.path.commonpath([abs_wdir, normed_path]) == abs_wdir
        if not is_valid_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        return f'Success: "{directory}" is within the working directory'

    except Exception as e:
        return f"Error: {e}"
