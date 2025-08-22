# file_read_write.py

def modify_file(input_file, output_file):
    try:
        with open(input_file,"r") as f:
            content = f.readlines()

        # Example modification: add line numbers
        modified = [f"{i+1}: {line}" for i, line in enumerate(content)]

        with open(output_file, "w") as f:
            f.writelines(modified)

        print(f"File '{input_file}' was modified and saved as '{output_file}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

