import unittest

from functions.get_file_content import get_file_content


class TestFunctionsGetFileContent(unittest.TestCase):
    def test_get_file_content_truncated(self):
        tcs = [
            ("calculator", "lorem.txt"),
            # ("calculator", "/bin/cat"),
            # ("calculator", "pkg/does_not_exist.py"),
        ]
        for tc in tcs:
            result = get_file_content(tc[0], tc[1])
            self.assertFalse(result.startswith("Error:"), f"{result}")
            self.assertEqual(len(result), 10051)
            self.assertTrue("truncated" in result, f"{result[-100:]}")
            # print(f"{tc[1]} length: {len(result)}")
            # print(f"{tc[1]} truncated: {'truncated' in result}")

    def test_get_file_content_not_truncated(self):
        tcs = [
            ("calculator", "main.py"),
            ("calculator", "pkg/calculator.py"),
        ]
        for tc in tcs:
            result = get_file_content(tc[0], tc[1])
            self.assertFalse(result.startswith("Error:"), f"{result}")
            self.assertLess(len(result), 10051)
            self.assertFalse("truncated" in result, f"{result[-100:]}")
            # print(result)
            # print(f"{tc[1]} length: {len(result)}")
            # print(f"{tc[1]} truncated: {'truncated' in result}")

    def test_get_file_content_outside(self):
        tcs = [
            ("calculator", "/bin/cat"),
            ("calculator", "pkg/does_not_exist.py"),
        ]
        for tc in tcs:
            result = get_file_content(tc[0], tc[1])
            self.assertTrue(result.startswith("Error:"), f"{result}")
            # print(result)
            # print(f"{tc[1]} length: {len(result)}")
            # print(f"{tc[1]} truncated: {'truncated' in result}")


# print(result)


if __name__ == "__main__":
    unittest.main()
