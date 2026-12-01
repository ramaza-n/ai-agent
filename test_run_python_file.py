from functions.run_python_file import run_python_file


def test():
    print("--- calculator/main.py ---")
    print(run_python_file("calculator", "main.py"))

    print("\n--- calculator/main.py ['3 + 5'] ---")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("\n--- calculator/tests.py ---")
    print(run_python_file("calculator", "tests.py"))

    print("\n--- ../main.py ---")
    print(run_python_file("calculator", "../main.py"))

    print("\n--- nonexistent.py ---")
    print(run_python_file("calculator", "nonexistent.py"))

    print("\n--- lorem.txt ---")
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    test()
