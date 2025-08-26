def read_and_modify_file():
    """
    Reads a file, modifies its content, and writes to a new file.
    Handles various file-related errors.
    """
    
    # Get filename from user
    filename = input("Enter the filename to read: ")
    
    try:
        # Try to open and read the file
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            
        print(f"Successfully read file: {filename}")
        
        # Modify the content (example: convert to uppercase and add line numbers)
        modified_content = modify_content(content)
        
        # Get output filename
        output_filename = get_output_filename(filename)
        
        # Write modified content to new file
        try:
            with open(output_filename, 'w', encoding='utf-8') as output_file:
                output_file.write(modified_content)
            
            print(f"Successfully created modified file: {output_filename}")
            
        except PermissionError:
            print(f"Error: Permission denied to write to '{output_filename}'")
        except IOError as e:
            print(f"Error writing to file '{output_filename}': {e}")
            
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found. Please check the filename and try again.")
    except PermissionError:
        print(f"Error: Permission denied to read '{filename}'")
    except UnicodeDecodeError:
        print(f"Error: Could not decode file '{filename}'. It may be a binary file or use a different encoding.")
    except IOError as e:
        print(f"Error reading file '{filename}': {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def modify_content(content):
    """
    Modify the file content according to specific rules.
    This is a sample modification - you can customize this function.
    """
    lines = content.split('\n')
    modified_lines = []
    
    # Add line numbers and convert to uppercase
    for i, line in enumerate(lines, 1):
        modified_line = f"{i:3d}. {line.upper()}"
        modified_lines.append(modified_line)
    
    return '\n'.join(modified_lines)

def get_output_filename(original_filename):
    """
    Generate a modified output filename.
    Example: input.txt -> input_modified.txt
    """
    import os
    
    # Split filename and extension
    name, ext = os.path.splitext(original_filename)
    
    # Create new filename
    output_filename = f"{name}_modified{ext}"
    
    # Handle case where output file already exists
    counter = 1
    while os.path.exists(output_filename):
        output_filename = f"{name}_modified_{counter}{ext}"
        counter += 1
    
    return output_filename

def main():
    """
    Main function to run the program.
    """
    print("File Modifier Program")
    print("=" * 30)
    
    while True:
        read_and_modify_file()
        
        # Ask if user wants to process another file
        another = input("\nDo you want to process another file? (y/n): ").lower()
        if another != 'y':
            print("Goodbye!")
            break
        print()

# Alternative simpler version with basic modifications
def simple_file_modifier():
    """
    A simpler version with basic file operations.
    """
    try:
        filename = input("Enter the filename to read: ")
        
        # Read file
        with open(filename, 'r') as file:
            content = file.read()
        
        # Simple modification: convert to uppercase
        modified_content = content.upper()
        
        # Write to new file
        output_filename = filename.replace('.', '_modified.')
        if output_filename == filename:  # If no extension
            output_filename += "_modified"
            
        with open(output_filename, 'w') as output_file:
            output_file.write(modified_content)
            
        print(f"Modified file created: {output_filename}")
        
    except FileNotFoundError:
        print("Error: File not found!")
    except PermissionError:
        print("Error: Permission denied!")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Run the comprehensive version
    main()
    
    # Uncomment the line below to run the simpler version instead
    # simple_file_modifier()