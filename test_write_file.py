from functions.write_file import write_file

def test_write_file() -> None:
    res = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    assert res == 'Successfully wrote to "lorem.txt" (28 characters written)'
    print(res)

    res = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    assert res == 'Successfully wrote to "pkg/morelorem.txt" (26 characters written)'
    print(res)

    res = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    assert res == 'Error: Cannot write to "/tmp/temp.txt" as it is outside the permitted working directory'
    print(res)

test_write_file()
