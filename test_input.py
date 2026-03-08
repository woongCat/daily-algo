import importlib.util
import sys
from io import StringIO
from pathlib import Path


def test_parser(number):
    test_file = Path(f"{number}.txt").read_text(encoding="utf-8")

    cases = test_file.split("===")

    tests = []

    for case in cases:
        case = case.strip()
        if not case:
            continue

        input_part, output_part = case.split("---")

        tests.append({"input": input_part.strip(), "output": output_part.strip()})

    return tests


def load_solution(number, directory="."):
    file_path = Path(directory) / f"{number}.py"

    spec = importlib.util.spec_from_file_location("solution", file_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return module


def run_test(module, test_input):
    stdin_backup = sys.stdin
    stdout_backup = sys.stdout

    sys.stdin = StringIO(test_input)
    sys.stdout = StringIO()

    try:
        module.main()
        output = sys.stdout.getvalue().strip()
    finally:
        sys.stdin = stdin_backup
        sys.stdout = stdout_backup

    return output

def run_tests(number):
    tests = test_parser(number)
    module = load_solution(number)

    for i, test in enumerate(tests, 1):
        result = run_test(module, test["input"])

        if result == test["output"]:
            print(f"Test {i}: PASS")
        else:
            print(f"Test {i}: FAIL")
            print("Expected:")
            print(test["input"])
            print(test["output"])
            print("Got:")
            print(result)
            
if __name__ == "__main__":
    run_tests(10828)