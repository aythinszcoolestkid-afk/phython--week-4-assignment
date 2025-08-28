# File Read & Write Challenge with Error Handling

# Ask the user for the filename
filename = input("Enter the name of the file to read: ")

try:
    # Try to open and read the original file
    with open(filename, "r") as file:
        content = file.read()
    
    # Modify the content (for example, make it uppercase)
    modified_content = content.upper()

    # Create a new filename for the modified file
    new_filename = "modified_" + filename

    # Write the modified content to the new file
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)

    print(f"Modified file saved as '{new_filename}' 🎉")

except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist ❌")
except PermissionError:
    print(f"Error: You do not have permission to read '{filename}' ❌")
except Exception as e:
    print(f"An unexpected error occurred: {e} ❌")
