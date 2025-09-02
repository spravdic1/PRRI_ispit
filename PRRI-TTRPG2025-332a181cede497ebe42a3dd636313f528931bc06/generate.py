import os
import argparse
import re
# Import parse_config function directly to avoid circular import
def parse_config(filename):
    """Parse the configuration file"""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()

        sections = content.split('# ')[1:]
        parsed_data = {}
        for section in sections:
            lines = section.strip().split('\n')
            if lines:
                title = lines[0].strip()
                # Filter out empty lines and comment lines
                items = [line.strip() for line in lines[1:] if line.strip() and not line.startswith('#')]
                parsed_data[title] = items
        return parsed_data
    except FileNotFoundError:
        print(f"Error: Configuration file {filename} not found!")
        return {}
    except Exception as e:
        print(f"Error parsing config: {e}")
        return {}

def generate_script(characters, npcs, backgrounds, output_dir, overwrite=False):
    """ 
    Generate the complete script.rpy file with all required sections for Fantasy TTRPG.
    Enhanced with better scene management and character positioning.
    """
    output_file_path = os.path.join(output_dir, 'game', 'script.rpy')

    # Check if the file exists and handle the overwrite scenario
    if os.path.exists(output_file_path) and not overwrite:
        if input(f"The file {output_file_path} already exists. Overwrite? (y/n): ").lower() != 'y':
            print("Operation cancelled.")
            return

    print("Generating Fantasy TTRPG RenPy Script...")
    
    # Creating content for the script.rpy file
    header = create_script_header()
    cover_image = 'image cover = "images/cover.png"'
    
    # Character definitions with better formatting
    character_definitions = '\n'.join([f'define {c.lower()} = Character( "{c.title()}", color="#ffd700" )' for c in characters])
    character_images = '\n'.join([f'image {c} = "images/characters/{c}.png"' for c in characters])
    
    # NPC definitions with different color - use unique identifiers
    npc_definitions = '\n'.join([f'define {n.lower().replace("_", "_")} = Character( "{n.replace("_", " ").title()}", color="#e94560" )' for n in npcs])
    npc_images = '\n'.join([f'image {n} = "images/npcs/{n}.png"' for n in npcs])
    
    # Background definitions
    background_definitions = '\n'.join([f'image {b} = "images/locations/{b}.png"' for b in backgrounds])

    # Enhanced sound and music system
    audio_system = create_audio_system()
    
    # Enhanced scene management system
    scene_system = create_scene_system(backgrounds)
    
    # Enhanced character management system
    character_system = create_character_system(characters, npcs)
    
    # Main game flow
    main_flow = create_main_game_flow()
    
    # Scene labels with enhanced positioning
    scene_labels = create_scene_labels(backgrounds)
    
    # Character labels with enhanced positioning
    character_labels = create_character_labels(characters + npcs)
    
    # End label
    end_label = "\n# END LABEL\n\nlabel end:\n    return"

    # Concatenating all parts to form the final content
    final_content = (
        f'{header}\n\n'
        f'# Cover image\n{cover_image}\n\n'
        f'# Characters\n{character_definitions}\n{character_images}\n\n'
        f'# NPCs\n{npc_definitions}\n{npc_images}\n\n'
        f'# Backgrounds\n{background_definitions}\n\n'
        f'{audio_system}\n'
        f'{scene_system}\n'
        f'{character_system}\n'
        f'{main_flow}\n'
        f'{scene_labels}\n'
        f'{character_labels}\n'
        f'{end_label}'
    )

    # Write the final content to the file
    try:
        with open(output_file_path, 'w', encoding='utf-8') as file:
            file.write(final_content)
        
        print(f"Script file generated successfully at {output_file_path}")
        print(f"Total scenes: {len(backgrounds)}")
        print(f"Total characters: {len(characters)}")
        print(f"Total NPCs: {len(npcs)}")
        
    except Exception as e:
        print(f"Error writing script file: {e}")
        raise

def create_script_header():
    """Create the script header with metadata"""
    return '''# Fantasy TTRPG RenPy Script
# Generated automatically by Fantasy TTRPG System
# This script manages all game scenes, characters, and audio

# Game Configuration
define config.name = "Fantasy TTRPG"
define config.version = "1.0"

# Screen resolution
define config.screen_width = 1024
define config.screen_height = 576

# Audio settings
define config.has_music = True
define config.has_sound = True

# Transitions
define config.enter_transition = Dissolve(0.2)
define config.exit_transition = Dissolve(0.2)'''

def create_audio_system():
    """Create enhanced audio system"""
    return '''# Enhanced Audio System
define snd = ""
define current_bgm = ""

init python:
    def play_sound_effect():
        """Play sound effect with error handling"""
        if snd and snd != "":
            try:
                renpy.sound.play(snd)
            except:
                renpy.notify("Sound effect not found")
    
    def play_background_music(bgm_file):
        """Play background music with error handling"""
        try:
            renpy.music.play(bgm_file, loop=True)
            global current_bgm
            current_bgm = bgm_file
        except:
            renpy.notify("Background music not found")
    
    def stop_background_music():
        """Stop background music"""
        try:
            renpy.music.stop()
            global current_bgm
            current_bgm = ""
        except:
            pass

# Custom listener screen for keyboard shortcuts
screen custom_listener():
    key "K_z" action [ Function( play_sound_effect ) ]
    key "K_m" action [ Function( stop_background_music ) ]'''

def create_scene_system(backgrounds):
    """Create enhanced scene management system"""
    return '''# Enhanced Scene Management System
init python:
    def change_scene(new_scene):
        """Change scene with transition effects"""
        global cscn
        if cscn != new_scene:
            cscn = new_scene
            renpy.scene()
            renpy.show(new_scene)
            renpy.transition(Dissolve(0.5))
    
    def get_scene_name(scene_id):
        """Get human-readable scene name"""
        return scene_id.replace("_", " ").title()'''

def create_character_system(characters, npcs):
    """Create enhanced character management system"""
    return '''# Enhanced Character Management System
init python:
    def show_character(char_name, position=0):
        """Show character at specified position with effects"""
        global cshw, pos
        
        if char_name not in cshw:
            cshw[pos] = char_name
            pos += 1
            
            # Position characters with effects
            if position == 0:  # Center
                renpy.show(char_name, at_list=[truecenter])
                renpy.transition(dissolve)
            elif position == 1:  # Right
                renpy.show(char_name, at_list=[right])
                renpy.transition(moveinright)
            elif position == 2:  # Left
                renpy.show(char_name, at_list=[left])
                renpy.transition(moveinleft)
            else:  # Custom position
                renpy.show(char_name)
                renpy.transition(dissolve)
    
    def hide_character(char_name):
        """Hide character with effect"""
        if char_name in cshw:
            renpy.hide(char_name)
            renpy.transition(dissolve)
            cshw.remove(char_name)'''

def create_main_game_flow():
    """Create main game flow"""
    return '''# Main Game Flow
label start:
    show screen custom_listener
    python:
        # Initialize variables without importing json
        cscn = " "
        cshw = [ "", "", "" ]
        pos = 0
        scn = ""  # Add scene variable
        shw = []  # Add show variable
        bgm = ""  # Add bgm variable
        snd = ""  # Add sound variable
    jump next

label next:
    python:
        # Use Ren'Py's built-in file handling
        global scn, shw, bgm, snd
        
        import json
        
        try:
            with renpy.open_file('next.json') as file:
                data = json.load(file)
            
            # Set the variables based on the JSON data
            scn = data.get("scene", "")
            shw = data.get("show", [])
            bgm = "audio/bcgsound/" + data.get("bgm", "") + ".mp3"
            snd = "audio/soundeffects/" + data.get("sound", "") + ".mp3"
        except:
            # Fallback values if JSON file is not found
            scn = ""
            shw = []
            bgm = "audio/bcgsound/.mp3"
            snd = "audio/soundeffects/.mp3"

    # AUDIO MANAGEMENT
    if bgm != "audio/bcgsound/.mp3":
        $ play_background_music(bgm)
    
    # SCENE MANAGEMENT
    $ change_scene(scn)
    
    # CHARACTER MANAGEMENT
    python:
        for char in shw:
            if char and char != "":
                show_character(char, pos % 3)
    
    # Wait for user input
    $ renpy.pause()'''

def create_scene_labels(backgrounds):
    """Create scene labels with enhanced functionality"""
    scene_labels = "\n# SCENE LABELS\n\n"
    
    for bg in backgrounds:
        scene_name = bg.replace("_", " ").title()
        scene_labels += f'''label {bg}:
    $ cscn = "{bg}"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene {bg}
    $ renpy.notify("Scene: {scene_name}")
    jump next

'''
    
    return scene_labels

def create_character_labels(characters):
    """Create character labels with enhanced positioning"""
    char_labels = "\n# CHARACTER AND NPC LABELS\n\n"
    
    for char in characters:
        char_name = char.replace("_", " ").title()
        char_labels += f'''label {char}:
    $ cshw[ pos ] = "{char}"
    if pos == 0:
        show {char} at truecenter with dissolve
    elif pos == 1:
        show {char} at right with moveinright
    elif pos == 2:
        show {char} at left with moveinleft
    else:
        show {char} with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: {char_name}")
    jump next

'''
    
    return char_labels

# Updating the main function to include the new generation function
def main():
    parser = argparse.ArgumentParser(description='Generate a Fantasy TTRPG RenPy script.rpy file based on a configuration file.')
    parser.add_argument('config_file', nargs='?', default='interface.conf', type=str, help='Path to the configuration file.')
    parser.add_argument('-O', '--overwrite', action='store_true', help='Overwrite existing script.rpy file without asking.')
    args = parser.parse_args()

    current_dir = os.path.dirname(os.path.realpath(__file__))
    config_file_path = os.path.join(current_dir, args.config_file)

    try:
        # Parse the config file
        data = parse_config(config_file_path)
        characters = data.get("Characters", [])
        npcs = data.get("NPCs", [])
        sound_effects = data.get("Sound effects", [])
        backgrounds = data.get("Backgrounds", [])
        bgms = data.get("Background music", [])

        if not backgrounds:
            print("No backgrounds found in configuration!")
            return False

        # Generate the complete script.rpy file
        generate_script(characters, npcs, backgrounds, current_dir, args.overwrite)
        return True
        
    except Exception as e:
        print(f"Error generating script: {e}")
        return False

if __name__ == "__main__":
    success = main()
    if not success:
        exit(1)

