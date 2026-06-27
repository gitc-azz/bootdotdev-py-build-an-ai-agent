from functions.get_files_info import get_files_info


def test_get_files_info() -> None:
    dirs = [".", "pkg", "/bin", "../", "main.py", "tests.py"]
    for d in dirs:
        print(f"Result for {d} diretory:")
        print(get_files_info("calculator", d))


test_get_files_info()

# print(get_files_info("calculator", "/bin"))
# print(get_files_info("calculator", "../"))
# print(get_files_info("calculator", "main.py"))
