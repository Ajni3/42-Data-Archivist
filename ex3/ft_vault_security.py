def secure_archive(filename, action=0, content="") -> tuple[bool, str]:
    try:
        if action == 0:
            with open(filename, 'r') as f:
                return (True, f.read())
        elif action == 1:
            with open(filename, 'w') as f:
                f.write(content)
                return (True, "Content successfully written to file")
        else:
            return (False, "Invalid action: use 0 for read, 1 for write")
    except Exception as e:
        return (False, str(e))


print("=== Cyber Archives Security ===\n")

print("Using 'secure_archive' to read from a nonexistent file:")
print(secure_archive('/not/existing/file'))

print("\nUsing 'secure_archive' to read from an inaccessible file:")
print(secure_archive('/etc/shadow'))

print("\nUsing 'secure_archive' to read from a regular file:")
print(secure_archive('ancient_fragment.txt'))

content = secure_archive('ancient_fragment.txt')[1]
print("\nUsing 'secure_archive' to write previous content to a new file:")
print(secure_archive('new_archive.txt', 1, content))
