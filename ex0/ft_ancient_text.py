import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage:  {sys.argv[0]} <file>")
        return

    filepath: str = sys.argv[1]

    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filepath}'")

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

    print("---")
    print()
    print(contents)
    print()
    print("---")


main()
