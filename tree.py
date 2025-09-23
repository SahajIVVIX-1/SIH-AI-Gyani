import os

def generate_tree_and_save(start_path, output_file_path):
    """
    Generates a visual folder tree diagram for a given path and saves it to a text file,
    ignoring .txt and .jpg files.

    Args:
        start_path (str): The starting directory path.
        output_file_path (str): The path to the text file where the tree will be saved.
    """
    if not os.path.isdir(start_path):
        print(f"Error: The path '{start_path}' is not a valid directory.")
        return

    try:
        with open(output_file_path, 'w', encoding='utf-8') as f:
            f.write(f"🌳 Tree for: {os.path.abspath(start_path)}\n")
            
            for root, dirs, files in os.walk(start_path):
                # Calculate the depth of the current directory relative to the start path
                level = root.replace(start_path, '').count(os.sep)
                
                # Create the indentation string
                indent = '│   ' * level + '├── ' if level > 0 else ''
                
                # Print the current directory
                dir_name = os.path.basename(root)
                if level > 0:
                    f.write(f"{indent[:-4]}└── {dir_name}/\n")
                
                # Print all files in the current directory
                for f_name in files:
                    # **Modification here:** Skip .txt and .jpg files
                    if not f_name.endswith(('.txt', '.jpg')):
                        f.write(f"{indent}{'│   ' * (len(dirs) > 0)}{'└── '}{f_name}\n")
            
        print(f"\n✅ Folder tree successfully saved to '{output_file_path}'")

    except IOError as e:
        print(f"Error: Could not write to file '{output_file_path}'. Reason: {e}")

# --- Example Usage ---
if __name__ == '__main__':
    # Define the path you want to get the folder tree for (use a raw string for Windows paths)
    my_path = r'P:\04_Projects\SIH\dataset_microplastic' 
    
    # Define the output file path
    output_file = 'folder_tree.txt'

    # Run the function
    generate_tree_and_save(my_path, output_file)