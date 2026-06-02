import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage:  {sys.argv[0]} <file>")
        return

    filepath: str = sys.argv[1]

    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filepath}'")
    print("---")
    # erorr = sys.stderr.write("'STDERR'")
    try:
        f: typing.IO = open(filepath, 'r')
        contents: str = f.read()
        f.close()
    except FileNotFoundError:

        print(f"Error opening file '{filepath}': "
              f"[Errno 2] No such file or directory: '{filepath}'")
        return
    except PermissionError:
        print(f"Error opening file '{filepath}': "
              f"[Errno 13] Permission denied: '{filepath}'")
        return
    except OSError as e:
        print(f"Error opening file '{filepath}': {e}")
        return

    print()
    print(contents, end="")
    print()
    print("---")
    print(f"File '{filepath}' closed.")
    print()
    print("Transform data:")
    print("---")
    print()

    transformed: str = contents.strip('\n').replace('\n', '#\n') + '#\n'
    print(transformed, end="")

    print()
    print("---")

    new_file: str = input("Enter new file name (or empty): ")

    if not new_file:
        print("Not saving data.")
        return

    print(f"Saving data to '{new_file}'")

    try:
        g: typing.IO = open(new_file, 'w')
        g.write(transformed)
        g.close()
    except OSError as e:
        print(f"Error saving file '{new_file}': {e}")
        return

    print(f"Data saved in file '{new_file}'.")


main()
