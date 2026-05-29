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


# with open("ancient_fragment.txt","r") as f:
#     size_to_read=10
    
#     f_contents = f.read(size_to_read)
#     print(f_contents,end="")
    
#     f_contents=f.read(size_to_read)  
#     print(f_contents)
#     # while len(f_contents)>0:
#     #     print(f_contents,end="*")
#     #     f_contents=f.read(size_to_read)
