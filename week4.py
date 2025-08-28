# Week 4 Assignment: File Handling and Error Handling

def read_and_modify_file(filename):
    try:
        # Open the file in read mode
        with open(filename, 'r') as file:
            content = file.read()

        # Modify content (make it uppercase here)
        modified_content = content.upper()

        # Write to new file
        new_filename = "modified_" + filename
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)

        print(f"✅ File has been modified and saved as {new_filename}")

    except FileNotFoundError:
        print("❌ Error: File not found. Please check the filename and try again.")
    except Exception as e:
        print("❌ An error occurred:", e)


# Main program
filename = input("Enter the filename you want to read: ")
read_and_modify_file(filename)