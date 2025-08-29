def file_read_write():
    try:
        # Ask the user for a filename
        filename = input("Enter the filename to read: ")

        # Try to open and read the file
        with open(filename, "r") as f:
            content = f.read()

        # Modify content (example: make all text uppercase)
        modified_content = content.upper()

        # Write modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as f:
            f.write(modified_content)

        print(f"Modified file saved as: {new_filename}")

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


# Run the program
file_read_write()
