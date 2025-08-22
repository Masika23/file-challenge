# error_handling_lab.py

def read_file():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, "r") as f:
            print("\n--- File Content ---")
            print(f.read())

    except FileNotFoundError:
        print(f"Error: '{filename}' not found.")

    except PermissionError:
        print(f"Error: You don't have permission to read '{filename}'.")

    except Exception as e:
        print(f"Unexpected error: {e}")


# Run program
read_file()