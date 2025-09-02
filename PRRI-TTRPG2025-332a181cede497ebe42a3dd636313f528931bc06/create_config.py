import os
import sys

def get_filenames_from_directory(directory_path, exclude_patterns=None):
    """
    Extract and sort filenames without extension from the given directory.
    Returns empty list if directory doesn't exist.
    """
    filenames = []
    try:
        if os.path.exists(directory_path):
            for filename in os.listdir(directory_path):
                if os.path.isfile(os.path.join(directory_path, filename)):
                    name, _ = os.path.splitext(filename)
                    
                    # Skip excluded patterns
                    if exclude_patterns:
                        should_exclude = False
                        for pattern in exclude_patterns:
                            if pattern in name:
                                should_exclude = True
                                break
                        if should_exclude:
                            continue
                    
                    filenames.append(name)
            filenames.sort()  # Sort the filenames alphabetically
        else:
            print(f"Warning: Directory {directory_path} does not exist")
    except Exception as e:
        print(f"Error reading directory {directory_path}: {e}")
    
    return filenames

def write_to_file(file_path, content, overwrite=False):
    """
    Write content to a file. Ask for overwrite permission if required.
    """
    try:
        if os.path.exists(file_path) and not overwrite:
            response = input(f"{file_path} already exists. Overwrite? (y/n): ").strip().lower()
            if response != 'y':
                print("Operation cancelled.")
                return False
        
        # Ensure directory exists (only if file_path has a directory)
        if os.path.dirname(file_path):
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        with open(file_path, 'w', encoding='utf-8') as file:
            file.write(content)
        
        print(f"Configuration file created: {file_path}")
        return True
    except Exception as e:
        print(f"Error writing to {file_path}: {e}")
        return False

def create_fantasy_config():
    """
    Create a fantasy-themed configuration with better organization
    """
    base_path = "./game"
    
    # Define sections with descriptions
    sections = {
        "# Characters": {
            "path": "images/characters",
            "description": "Player characters and main protagonists"
        },
        "# NPCs": {
            "path": "images/npcs", 
            "description": "Non-player characters and creatures"
        },
        "# Sound effects": {
            "path": "audio/soundeffects",
            "description": "Sound effects for actions and events"
        },
        "# Background music": {
            "path": "audio/bcgsound",
            "description": "Background music for scenes and atmosphere"
        },
        "# Backgrounds": {
            "path": "images/locations",
            "description": "Scene backgrounds and locations"
        }
    }

    content = ""
    
    total_resources = 0
    
    for section, info in sections.items():
        full_path = os.path.join(base_path, info["path"])
        
        # Apply exclusions for NPCs
        exclude_patterns = None
        if section == "# NPCs":
            exclude_patterns = ["_empty"]
        
        filenames = get_filenames_from_directory(full_path, exclude_patterns)
        
        content += f"{section}\n"
        
        if filenames:
            content += "\n".join(filenames) + "\n"
            total_resources += len(filenames)
            print(f"Found {len(filenames)} {section.lower().replace('# ', '')}")
        else:
            content += "# No resources found\n"
            print(f"Warning: No {section.lower().replace('# ', '')} found")
        
        content += "\n"
    
    content += f"# Total resources: {total_resources}\n"
    
    return content

def main(overwrite=False):
    """
    Main function to create the configuration file
    """
    print("Fantasy TTRPG Configuration Generator")
    print("=" * 50)
    
    # Check if game directory exists
    if not os.path.exists("./game"):
        print("Error: 'game' directory not found!")
        print("Please ensure you're running this from the project root directory.")
        return False
    
    # Create configuration content
    config_content = create_fantasy_config()
    
    # Write configuration file
    success = write_to_file("interface.conf", config_content, overwrite)
    
    if success:
        print("\nConfiguration file generated successfully!")
        print("You can now run the Fantasy TTRPG application!")
        return True
    else:
        print("\nFailed to generate configuration file!")
        return False

if __name__ == "__main__":
    overwrite_flag = '-O' in sys.argv
    success = main(overwrite_flag)
    sys.exit(0 if success else 1)

