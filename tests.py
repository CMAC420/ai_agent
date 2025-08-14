from functions.run_python import run_python_file

print(run_python_file("calculator", "main.py"))
print("=" * 50)
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print("=" * 50)
print(run_python_file("calculator", "tests.py"))
print("=" * 50)
print(run_python_file("calculator", "../main.py"))  # Should return security error
print("=" * 50)
print(run_python_file("calculator", "nonexistent.py"))  # Should return not found error

