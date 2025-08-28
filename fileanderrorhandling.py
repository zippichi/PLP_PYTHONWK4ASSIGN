# Create your own GitHub repository and submit it 
# with the following tasks completed in a single Python file.
    # File Read & Write Challenge 🖋️: 
    # Create a program that reads a file and writes a modified version to a new file.
zeepys_thoughts_notebook = input("Enter the name of the file to read: ")
# display the filename as entered by the user
filename = zeepys_thoughts_notebook
print(f"Filename entered: {filename}")
try:
    with open(zeepys_thoughts_notebook, 'r') as file:
        content = file.read()
    
    modified_content = content.upper()  # Example modification: convert to uppercase
    # Write modified content to a new file
    # print the type of modification
    print("Modification: Converted content to uppercase.")
    
    new_filename = "modified_" + filename
    with open(new_filename, 'w') as new_file:
        new_file.write(modified_content)
    
    print(f"Modified content written to {new_filename}")

except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except IOError:
    print(f"Error: Could not read or write to file '{filename}'.")

    # Error Handling Lab 🧪: 
    # Ask the user for a filename and handle errors if it doesn’t exist or can’t be read. 
