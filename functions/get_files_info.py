import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        path, ok = _validate_path_dir(working_directory, directory)
        if not ok:
            return path
        ret = ""
        for entry in os.scandir(path):
            ret += f"  - {entry.name}: file_size={entry.stat().st_size} bytes, is_dir={entry.is_dir()}\n"

        return ret

    except Exception as e:
        return f"Error: {e}"


# If it fails return an error message in the form 'Error: <msg>', returns None otherwise
def _validate_path_dir(
    working_directory: str, directory: str = "."
) -> tuple[str, bool]:
    normed_path_or_err, ok = validate_path(working_directory, directory)
    if not ok:
        return normed_path_or_err, False

    if not os.path.isdir(normed_path_or_err):
        return f'Error: "{directory}" is not a directory', False

    return normed_path_or_err, True


def validate_path(working_directory: str, file_path: str = ".") -> tuple[str, bool]:
    """ Either return a normed path and True if the file is in the working_directory.
        Otherwise, return an error message and False """
    abs_wdir = os.path.abspath(working_directory)
    joined_path = os.path.join(abs_wdir, file_path)
    normed_path = os.path.normpath(joined_path)
    is_valid_path = os.path.commonpath([abs_wdir, normed_path]) == abs_wdir
    if not is_valid_path:
        return (
            f'Error: Cannot list "{file_path}" as it is outside the permitted working directory',
            False,
        )

    return normed_path, True
