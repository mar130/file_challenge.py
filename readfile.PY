def process_file():
    try:
        # Ask user for the input filename
        input_filename = input("Please enter the input filename (e.g., input.txt): ")
        
        # Read the contents of the input file
        with open(input_filename, 'r') as file:
            content = file.read()
            word_count = len(content.split())
            upper_content = content.upper()

        # Write the modified content to a new file
        output_filename = "output.txt"
        with open(output_filename, 'w') as file:
            file.write(f"Word count: {word_count}\n")
            file.write(upper_content)

        print(f"New file '{output_filename}' created successfully!")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' was not found. Please check the filename and try again.")
    except PermissionError:
        print(f"Error: Permission denied to read '{input_filename}' or write to '{output_filename}'. Check your access rights.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the program
if __name__  == "__main__":
    process_file()