from functions.get_file_content import get_file_content

def run_tests():
    print('get_file_content("calculator", "main.py"):\n')
    print(get_file_content("calculator", "main.py"))
    print("\n" + "-"*80 + "\n")

    print('get_file_content("calculator", "pkg/calculator.py"):\n')
    print(get_file_content("calculator", "pkg/calculator.py"))
    print("\n" + "-"*80 + "\n")

    print('get_file_content("calculator", "/bin/cat"):\n')
    print(get_file_content("calculator", "/bin/cat"))
    print("\n" + "-"*80 + "\n")

    print('get_file_content("calculator", "pkg/does_not_exist.py"):\n')
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
    print("\n" + "-"*80 + "\n")

if __name__ == "__main__":
    run_tests()