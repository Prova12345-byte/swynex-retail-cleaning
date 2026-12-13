from pathlib import Path
import tempfile

def validate_input_file(file_path):
    if not file_path.exists():
        raise FileNotFoundError("Input file does not exist.")

    if file_path.stat().st_size == 0:
        raise ValueError("Input file is empty.")

    return True


with tempfile.TemporaryDirectory() as temp_dir:
    temp_path = Path(temp_dir)

    # Test 1: Missing input file
    missing_file = temp_path / "missing.csv"

    try:
        validate_input_file(missing_file)
    except FileNotFoundError:
        print("PASS: Missing input file detected.")

    # Test 2: Empty input file
    empty_file = temp_path / "empty.csv"
    empty_file.touch()

    try:
        validate_input_file(empty_file)
    except ValueError:
        print("PASS: Empty input file detected.")