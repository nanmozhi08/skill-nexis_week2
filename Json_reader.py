
import json
import os


def create_sample_file(filename):
    """Create a sample JSON file if the user does not have one."""
    sample = {
        "students": [
            {"name": "Anu", "roll_no": 101, "marks": {"maths": 90, "science": 85}},
            {"name": "Ravi", "roll_no": 102, "marks": {"maths": 78, "science": 88}},
        ],
        "college": "Panimalar Engineering College",
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(sample, f, indent=4)
    print(f"Sample file '{filename}' created.")


def print_formatted(data, indent=0):
    """Recursively print JSON data in a readable format."""
    space = "  " * indent
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                print(f"{space}{key}:")
                print_formatted(value, indent + 1)
            else:
                print(f"{space}{key}: {value}")
    elif isinstance(data, list):
        for i, item in enumerate(data, start=1):
            print(f"{space}[{i}]")
            print_formatted(item, indent + 1)
    else:
        print(f"{space}{data}")


def main():
    filename = input("Enter JSON file name (e.g. data.json): ").strip()

    if not os.path.exists(filename):
        choice = input("File not found. Create a sample file? (y/n): ").lower()
        if choice == "y":
            create_sample_file(filename)
        else:
            return

    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        print("Error: The file does not contain valid JSON.")
        return

    print("\n--- Formatted Output ---")
    print_formatted(data)

    print("\n--- Pretty JSON ---")
    print(json.dumps(data, indent=4))


if __name__ == "__main__":
    main()
