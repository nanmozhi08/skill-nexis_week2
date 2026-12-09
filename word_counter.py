def count_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    lines = content.splitlines()
    words = content.split()
    characters = len(content)
    characters_no_spaces = len(content.replace(" ", "").replace("\n", ""))

    return len(lines), len(words), characters, characters_no_spaces


def main():
    filename = input("Enter text file name (e.g. sample.txt): ").strip()

    try:
        lines, words, chars, chars_no_space = count_file(filename)
    except FileNotFoundError:
        print(f"Error: '{filename}' not found. Create it in the same folder first.")
        return

    print("\n--- File Statistics ---")
    print(f"Lines                     : {lines}")
    print(f"Words                     : {words}")
    print(f"Characters (with spaces)  : {chars}")
    print(f"Characters (no spaces)    : {chars_no_space}")


if __name__ == "__main__":
    main()
