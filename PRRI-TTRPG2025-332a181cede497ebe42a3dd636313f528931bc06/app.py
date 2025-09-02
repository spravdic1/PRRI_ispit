#!/usr/bin/env python3
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import pygame
import os
import subprocess
import threading
from PIL import Image, ImageTk
import create_config
import generate

pygame.mixer.init()

COLORS = {
    'bg_dark': '#1a1a2e',      # Dark blue
    'bg_medium': '#16213e',    # Medium blue
    'bg_light': '#0f3460',     # Light blue
    'accent_purple': '#8b5cf6', # Purple accent
    'accent_blue': '#3b82f6',   # Blue accent
    'text_white': '#ffffff',    # White text
    'text_gray': '#cccccc',     # Gray text
    'border_purple': '#7c3aed'  # Purple border
}

DEFAULT_LOCATION = ''
DEFAULT_BGM = ''

class SimpleStyle:
    """Simple styling for the interface"""
    
    @staticmethod
    def apply_style(root):
        """Apply simple style to the root window"""
        root.configure(bg=COLORS['bg_dark'])
        
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('Simple.TLabelframe', 
                       background=COLORS['bg_medium'],
                       bordercolor=COLORS['border_purple'],
                       borderwidth=2,
                       relief='raised')
        
        style.configure('Simple.TLabelframe.Label', 
                       background=COLORS['bg_medium'],
                       foreground=COLORS['accent_purple'],
                       font=('Arial', 12, 'bold'))
        
        style.configure('Simple.TButton',
                       background=COLORS['bg_light'],
                       foreground=COLORS['text_white'],
                       bordercolor=COLORS['border_purple'],
                       borderwidth=2,
                       relief='raised',
                       font=('Arial', 10, 'bold'))
        
        style.map('Simple.TButton',
                 background=[('active', COLORS['accent_purple']),
                           ('pressed', COLORS['bg_light'])])
        
        style.configure('Simple.TCheckbutton',
                       background=COLORS['bg_medium'],
                       foreground=COLORS['text_white'],
                       font=('Arial', 9))
        
        style.configure('Simple.TRadiobutton',
                       background=COLORS['bg_medium'],
                       foreground=COLORS['text_white'],
                       font=('Arial', 9))

def parse_config(filename):
    """Parse the configuration file"""
    try:
        with open(filename, 'r') as file:
            content = file.read()

        sections = content.split('# ')[1:]
        parsed_data = {}
        for section in sections:
            title, *items = section.strip().split('\n')
            parsed_data[title.strip()] = [item.strip() for item in items]

        return parsed_data
    except FileNotFoundError:
        messagebox.showerror("Error", f"Configuration file {filename} not found!")
        return {}

def write_json(selected_scene, selected_show, selected_sound, selected_bgm):
    """Write configuration to JSON file"""
    try:
        data = {
            "scene": selected_scene.get() or DEFAULT_LOCATION,
            "show": [item for item in selected_show if selected_show[item].get()][:3],
            "sound": selected_sound,
            "bgm": selected_bgm.get() or DEFAULT_BGM
        }
        
        with open('game/next.json', 'w') as file:
            json.dump(data, file, indent=4)
            
        messagebox.showinfo("Success", "Configuration saved successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save configuration: {str(e)}")

def play_sound(sound_name):
    """Play sound effect"""
    try:
        sound_path = os.path.join('game', 'audio', 'soundeffects', f"{sound_name}.mp3")
        if os.path.exists(sound_path):
            pygame.mixer.music.load(sound_path)
            pygame.mixer.music.play()
        else:
            messagebox.showwarning("Warning", f"Sound file {sound_name}.mp3 not found!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to play sound: {str(e)}")

def play_bgm(bgm_name):
    """Play background music"""
    try:
        bgm_path = os.path.join('game', 'audio', 'bcgsound', f"{bgm_name}.mp3")
        if os.path.exists(bgm_path):
            pygame.mixer.music.load(bgm_path)
            pygame.mixer.music.play(-1)  
        else:
            messagebox.showwarning("Warning", f"BGM file {bgm_name}.mp3 not found!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to play BGM: {str(e)}")

class SimpleTTRPGApp(tk.Tk):
    """Simple TTRPG Game Master Application"""
    
    def __init__(self, config_data):
        super().__init__()
        
        SimpleStyle.apply_style(self)
        
        self.title("TTRPG Game Master Control")
        self.geometry("1200x800")
        self.configure(bg=COLORS['bg_dark'])
        
        self.center_window()
        
        self.config_data = config_data
        
        # Varijable
        self.selected_scene = tk.StringVar()
        self.selected_show = {item: tk.BooleanVar() for item in config_data.get('NPCs', []) + config_data.get('Characters', [])}
        self.selected_sound = ""
        self.selected_bgm = tk.StringVar()
        self.current_bgm = None
        
        self.hidden_characters = set()
        
        self.create_interface()
        
        if config_data.get('Backgrounds'):
            self.selected_scene.set(config_data['Backgrounds'][0])
        if config_data.get('Background music'):
            self.selected_bgm.set(config_data['Background music'][0])
    
    def center_window(self):
        """Center the window on the screen"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_interface(self):
        """Create the organized interface with clear sections in vertical layout"""
        # Title
        title_label = tk.Label(self, 
                              text="TTRPG Game Master Control",
                              font=('Arial', 18, 'bold'),
                              bg=COLORS['bg_dark'],
                              fg=COLORS['accent_purple'])
        title_label.pack(pady=10)
        
        self.main_frame = tk.Frame(self, bg=COLORS['bg_dark'])
        self.main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.create_scenes_section(self.main_frame)
        self.create_characters_section(self.main_frame)
        self.create_audio_section(self.main_frame)
        self.create_controls_section(self.main_frame)
        
        self.status_label = tk.Label(self,
                                   text="Ready",
                                   font=('Arial', 9),
                                   bg=COLORS['bg_light'],
                                   fg=COLORS['text_white'])
        self.status_label.pack(fill='x', side='bottom')
    
    def refresh_scenes_section(self):
        """Refresh the scenes section to show newly added locations"""
        try:
            chars_section = None
            audio_section = None
            controls_section = None
            
            for child in self.main_frame.winfo_children():
                if hasattr(child, 'cget') and child.cget('text') == "Characters & NPCs":
                    chars_section = child
                elif hasattr(child, 'cget') and child.cget('text') == "Audio Controls":
                    audio_section = child
                elif hasattr(child, 'cget') and child.cget('text') == "Game Controls":
                    controls_section = child
            
            if hasattr(self, 'scenes_frame'):
                self.scenes_frame.destroy()
            
            self.create_scenes_section(self.main_frame)
            
            if chars_section:
                chars_section.pack_configure(before=None)
                chars_section.pack(fill='x', pady=(0, 10))
            if audio_section:
                audio_section.pack_configure(before=None)
                audio_section.pack(fill='x', pady=(0, 10))
            if controls_section:
                controls_section.pack_configure(before=None)
                controls_section.pack(fill='x', pady=(0, 10))
                
            self.scenes_frame.pack_configure(before=chars_section if chars_section else None)
            
        except Exception as e:
            messagebox.showerror("Greška", f"Greška pri osvježavanju sučelja: {str(e)}")

    def create_scenes_section(self, parent):
        """Create scenes selection section"""
        self.scenes_frame = ttk.LabelFrame(parent, text="Scenes & Locations", style='Simple.TLabelframe')
        self.scenes_frame.pack(fill='x', pady=(0, 10))
        
        container = tk.Frame(self.scenes_frame, bg=COLORS['bg_medium'])
        container.pack(fill='x', padx=5, pady=5)
        
        self.scenes_grid = tk.Frame(container, bg=COLORS['bg_medium'])
        self.scenes_grid.pack(side='left', fill='both', expand=True)
        
        button_frame = tk.Frame(container, bg=COLORS['bg_medium'])
        button_frame.pack(side='right', padx=(10, 0))
        
        scenes = self.config_data.get('Backgrounds', [])
        for i, scene in enumerate(scenes):
            row = i // 4  # 4 scenes per row
            col = i % 4
            
            rb = ttk.Radiobutton(self.scenes_grid,
                               text=scene.replace('_', ' ').title(),
                               variable=self.selected_scene,
                               value=scene,
                               style='Simple.TRadiobutton')
            rb.grid(row=row, column=col, sticky='w', padx=10, pady=2)
        
        add_location_btn = ttk.Button(button_frame,
                                    text="Add",
                                    command=self.on_add_location,
                                    style='Simple.TButton')
        add_location_btn.pack(anchor='n')  
    
    def create_characters_section(self, parent):
        """Create characters and NPCs section"""
        chars_frame = ttk.LabelFrame(parent, text="Characters & NPCs", style='Simple.TLabelframe')
        chars_frame.pack(fill='x', pady=(0, 10))
        
        char_subframe = tk.Frame(chars_frame, bg=COLORS['bg_medium'])
        char_subframe.pack(fill='x', padx=5, pady=3)
        
        char_label = tk.Label(char_subframe, text="Player Characters:", 
                             bg=COLORS['bg_medium'], fg=COLORS['accent_purple'], font=('Arial', 10, 'bold'))
        char_label.pack(anchor='w')
        
        char_grid = tk.Frame(char_subframe, bg=COLORS['bg_medium'])
        char_grid.pack(fill='x', pady=3)
        
        characters = self.config_data.get('Characters', [])
        for i, char in enumerate(characters):
            row = i // 3  # 3 per row
            col = i % 3
            
            char_frame = tk.Frame(char_grid, bg=COLORS['bg_medium'])
            char_frame.grid(row=row, column=col, sticky='w', padx=5, pady=2)
            
            cb = ttk.Checkbutton(char_frame,
                               text=char.replace('_', ' ').title(),
                               variable=self.selected_show[char],
                               command=lambda c=char: self.on_character_click(c),
                               style='Simple.TCheckbutton')
            cb.pack(side='left')
            
            delete_btn = tk.Button(char_frame,
                                 text="🗑️",
                                 font=('Arial', 8),
                                 bg=COLORS['accent_purple'],
                                 fg=COLORS['text_white'],
                                 relief='flat',
                                 command=lambda c=char: self.on_delete_character(c))
            delete_btn.pack(side='right', padx=(3, 0))
            
            if not hasattr(self, 'character_frames'):
                self.character_frames = {}
            self.character_frames[char] = char_frame
        
        npc_subframe = tk.Frame(chars_frame, bg=COLORS['bg_medium'])
        npc_subframe.pack(fill='x', padx=5, pady=3)
        
        npc_label = tk.Label(npc_subframe, text="NPCs & Creatures:", 
                            bg=COLORS['bg_medium'], fg=COLORS['accent_purple'], font=('Arial', 10, 'bold'))
        npc_label.pack(anchor='w')
        
        npc_grid = tk.Frame(npc_subframe, bg=COLORS['bg_medium'])
        npc_grid.pack(fill='x', pady=3)
        
        npcs = self.config_data.get('NPCs', [])
        for i, npc in enumerate(npcs):
            row = i // 7  # 7 per row
            col = i % 7
            
            npc_frame = tk.Frame(npc_grid, bg=COLORS['bg_medium'])
            npc_frame.grid(row=row, column=col, sticky='w', padx=3, pady=1)
            
            cb = ttk.Checkbutton(npc_frame,
                               text=npc.replace('_', ' ').title(),
                               variable=self.selected_show[npc],
                               command=lambda n=npc: self.on_npc_click(n),
                               style='Simple.TCheckbutton')
            cb.pack(side='left')
            
            delete_btn = tk.Button(npc_frame,
                                 text="🗑️",
                                 font=('Arial', 8),
                                 bg=COLORS['accent_purple'],
                                 fg=COLORS['text_white'],
                                 relief='flat',
                                 command=lambda n=npc: self.on_delete_npc(n))
            delete_btn.pack(side='right', padx=(2, 0))
            
            if not hasattr(self, 'npc_frames'):
                self.npc_frames = {}
            self.npc_frames[npc] = npc_frame
    
    def on_add_location(self):
        """Handle adding new location from file"""
        try:
            file_path = filedialog.askopenfilename(
                title="Odaberite sliku za novu lokaciju",
                filetypes=[
                    ("Image files", "*.png *.jpg *.jpeg *.gif *.bmp"),
                    ("PNG files", "*.png"),
                    ("JPEG files", "*.jpg *.jpeg"),
                    ("All files", "*.*")
                ]
            )
            
            if file_path:
                filename = os.path.basename(file_path)
                name, ext = os.path.splitext(filename)
                
                locations_dir = os.path.join("game", "images", "locations")
                os.makedirs(locations_dir, exist_ok=True)
                
                import shutil
                new_file_path = os.path.join(locations_dir, filename)
                shutil.copy2(file_path, new_file_path)
                
                self.refresh_locations()
                
                messagebox.showinfo("Uspjeh", 
                                  f"Lokacija '{name}' uspješno dodana!\n"
                                  f"Datoteka kopirana u: {new_file_path}")
                
        except Exception as e:
            messagebox.showerror("Greška", f"Greška pri dodavanju lokacije: {str(e)}")
    
    def refresh_locations(self):
        """Refresh locations after adding new one"""
        try:
            create_config.main(overwrite=True)
            
            self.config_data = parse_config('interface.conf')
            
            generate.generate_script(
                self.config_data.get('Characters', []),
                self.config_data.get('NPCs', []),
                self.config_data.get('Backgrounds', []),
                os.getcwd(),
                True
            )
            
            if not self.selected_scene.get() or self.selected_scene.get() not in self.config_data.get('Backgrounds', []):
                backgrounds = self.config_data.get('Backgrounds', [])
                if backgrounds:
                    self.selected_scene.set(backgrounds[0])
            
            self.refresh_scenes_section()
            
            self.status_label.config(text="Lokacije osvježene")
            
        except Exception as e:
            messagebox.showerror("Greška", f"Greška pri osvježavanju: {str(e)}")
    
    def create_audio_section(self, parent):
        """Create audio controls section"""
        audio_frame = ttk.LabelFrame(parent, text="Audio Controls", style='Simple.TLabelframe')
        audio_frame.pack(fill='x', pady=(0, 10))
        
        sfx_subframe = tk.Frame(audio_frame, bg=COLORS['bg_medium'])
        sfx_subframe.pack(fill='x', padx=5, pady=3)
        
        sfx_label = tk.Label(sfx_subframe, text="Sound Effects:", 
                            bg=COLORS['bg_medium'], fg=COLORS['accent_purple'], font=('Arial', 10, 'bold'))
        sfx_label.pack(anchor='w')
        
        sfx_buttons = tk.Frame(sfx_subframe, bg=COLORS['bg_medium'])
        sfx_buttons.pack(fill='x', pady=3)
        
        for sfx in self.config_data.get('Sound effects', []):
            btn = ttk.Button(sfx_buttons, 
                           text=sfx.replace('_', ' ').title(),
                           command=lambda s=sfx: self.on_sound_click(s),
                           style='Simple.TButton')
            btn.pack(side='left', padx=5, pady=2)
        
        bgm_subframe = tk.Frame(audio_frame, bg=COLORS['bg_medium'])
        bgm_subframe.pack(fill='x', padx=5, pady=3)
        
        bgm_label = tk.Label(bgm_subframe, text="Background Music:", 
                            bg=COLORS['bg_medium'], fg=COLORS['accent_purple'], font=('Arial', 10, 'bold'))
        bgm_label.pack(anchor='w')
        
        bgm_buttons = tk.Frame(bgm_subframe, bg=COLORS['bg_medium'])
        bgm_buttons.pack(fill='x', pady=3)
        
        for bgm in self.config_data.get('Background music', []):
            btn = ttk.Button(bgm_buttons, 
                           text=bgm.replace('_', ' ').title(),
                           command=lambda b=bgm: self.on_bgm_click(b),
                           style='Simple.TButton')
            btn.pack(side='left', padx=5, pady=2)
    
    def create_controls_section(self, parent):
        """Create main control buttons section"""
        controls_frame = ttk.LabelFrame(parent, text="Game Controls", style='Simple.TLabelframe')
        controls_frame.pack(fill='x', pady=(0, 10))
        
        buttons_frame = tk.Frame(controls_frame, bg=COLORS['bg_medium'])
        buttons_frame.pack(fill='x', padx=5, pady=5)
        
        save_btn = ttk.Button(buttons_frame,
                            text="Save Configuration",
                            command=self.on_save,
                            style='Simple.TButton')
        save_btn.pack(side='left', padx=(0, 10))
        
        launch_btn = ttk.Button(buttons_frame,
                              text="Launch Game",
                              command=self.on_launch,
                              style='Simple.TButton')
        launch_btn.pack(side='left')
        
        restore_btn = ttk.Button(buttons_frame,
                               text="Vrati sve likove",
                               command=self.on_restore_all,
                               style='Simple.TButton')
        restore_btn.pack(side='left', padx=(10, 0))
        
        ai_chat_btn = ttk.Button(buttons_frame,
                                text="AI Chat",
                                command=self.on_ai_chat,
                                style='Simple.TButton')
        ai_chat_btn.pack(side='right', padx=(0, 10))
    
    def on_character_click(self, char_name):
        """Handle character checkbox click with limit of 1 player character"""
        if self.selected_show[char_name].get():
            selected_chars = sum(1 for char in self.config_data.get('Characters', []) 
                               if self.selected_show[char].get())
            
            if selected_chars > 1:
                self.selected_show[char_name].set(False)
                messagebox.showwarning("Ograničenje odabira", 
                                     "Možete odabrati samo jednog igrača!")
                self.status_label.config(text="Ograničenje: maksimalno 1 igrač")
            else:
                self.status_label.config(text=f"Odabran igrač: {char_name.replace('_', ' ').title()}")
        else:
            self.status_label.config(text=f"Uklonjen igrač: {char_name.replace('_', ' ').title()}")
    
    def on_npc_click(self, npc_name):
        """Handle NPC checkbox click with limit of 2 NPCs"""
        if self.selected_show[npc_name].get():
            selected_npcs = sum(1 for npc in self.config_data.get('NPCs', []) 
                              if self.selected_show[npc].get())
            
            if selected_npcs > 2:
                self.selected_show[npc_name].set(False)
                messagebox.showwarning("Ograničenje odabira", 
                                     "Možete odabrati maksimalno 2 NPC-a!")
                self.status_label.config(text="Ograničenje: maksimalno 2 NPC-a")
            else:
                self.status_label.config(text=f"Odabran NPC: {npc_name.replace('_', ' ').title()}")
        else:
            # NPC is being unchecked
            self.status_label.config(text=f"Uklonjen NPC: {npc_name.replace('_', ' ').title()}")
    
    def on_delete_character(self, char_name):
        """Hide character from interface temporarily"""
        if char_name in self.character_frames:
            self.character_frames[char_name].pack_forget()
            self.character_frames[char_name].grid_remove()
            self.hidden_characters.add(char_name)
            self.status_label.config(text=f"Lik {char_name.replace('_', ' ').title()} privremeno uklonjen")
    
    def on_delete_npc(self, npc_name):
        """Hide NPC from interface temporarily"""
        if npc_name in self.npc_frames:
            self.npc_frames[npc_name].pack_forget()
            self.npc_frames[npc_name].grid_remove()
            self.hidden_characters.add(npc_name)
            self.status_label.config(text=f"NPC {npc_name.replace('_', ' ').title()} privremeno uklonjen")
    
    def on_restore_all(self):
        """Restore all hidden characters and NPCs"""
        restored_count = 0
        
        # Restore hidden characters
        for char_name in list(self.hidden_characters):
            if char_name in self.character_frames:
                self.character_frames[char_name].grid()
                restored_count += 1
            elif char_name in self.npc_frames:
                self.npc_frames[char_name].grid()
                restored_count += 1
        
        # Clear hidden characters set
        self.hidden_characters.clear()
        
        if restored_count > 0:
            self.status_label.config(text=f"Vraćeno {restored_count} skrivenih likova")
        else:
            self.status_label.config(text="Nema skrivenih likova za vraćanje")
    
    def on_ai_chat(self):
        """Open AI Chat interface"""
        try:
            from ai_chat import AIChatWindow
            self.ai_chat_window = AIChatWindow(self)
        except ImportError:
            messagebox.showerror("Greška", "AI Chat modul nije dostupan. Provjerite da li ai_chat.py postoji.")
    
    def on_sound_click(self, sound_name):
        """Handle sound effect button click"""
        self.selected_sound = sound_name
        self.status_label.config(text=f"Playing sound: {sound_name}")
        play_sound(sound_name)
    
    def on_bgm_click(self, bgm_name):
        """Handle background music button click"""
        self.selected_bgm.set(bgm_name)
        self.status_label.config(text=f"Playing BGM: {bgm_name}")
        play_bgm(bgm_name)
    
    def on_save(self):
        """Save current configuration"""
        write_json(self.selected_scene, self.selected_show, self.selected_sound, self.selected_bgm)
        self.status_label.config(text="Configuration saved!")
    
    def on_launch(self):
        """Launch the game"""
        try:
            self.status_label.config(text="Launching game...")
            
            try:
                result = subprocess.run(["renpy", "--version"], 
                                      capture_output=True, 
                                      text=True, 
                                      timeout=5)
                if result.returncode == 0:
                    subprocess.Popen(["renpy", os.getcwd()])
                    self.status_label.config(text="Game launched!")
                    return
            except (subprocess.TimeoutExpired, subprocess.CalledProcessError, FileNotFoundError):
                pass
            
            current_dir = os.getcwd()
            renpy_exe = os.path.join(current_dir, "renpy-8.4.1-sdk", "renpy.exe")
            
            if os.path.exists(renpy_exe):
                subprocess.Popen([renpy_exe, current_dir])
                self.status_label.config(text="Game launched!")
            else:
                renpy_py = os.path.join(current_dir, "renpy-8.4.1-sdk", "renpy.py")
                if os.path.exists(renpy_py):
                    subprocess.Popen(["python", renpy_py, current_dir])
                    self.status_label.config(text="Game launched!")
                else:
                    messagebox.showerror("Error", 
                                       "Ren'Py not found!\n\n"
                                       "Please ensure one of the following exists:\n"
                                       "1. Ren'Py is installed and 'renpy' command is available\n"
                                       "2. renpy-8.4.1-sdk/renpy.exe exists\n"
                                       "3. renpy-8.4.1-sdk/renpy.py exists")
                    self.status_label.config(text="Ren'Py not found")
                    
        except Exception as e:
            messagebox.showerror("Error", f"Failed to launch game: {str(e)}")
            self.status_label.config(text="Failed to launch game")
    


def main():
    """Main application entry point"""
    try:
        create_config.main(overwrite=True)
        
        current_dir = os.path.dirname(os.path.realpath(__file__))
        config_file_path = os.path.join(current_dir, 'interface.conf')
        
        data = generate.parse_config(config_file_path)
        characters = data.get("Characters", [])
        npcs = data.get("NPCs", [])
        sound_effects = data.get("Sound effects", [])
        backgrounds = data.get("Backgrounds", [])
        bgms = data.get("Background music", [])
        
        global DEFAULT_LOCATION, DEFAULT_BGM
        if backgrounds:
            DEFAULT_LOCATION = backgrounds[0]
        if bgms:
            DEFAULT_BGM = bgms[0]
        
        generate.generate_script(characters, npcs, backgrounds, current_dir, True)
        
        config = parse_config('interface.conf')
        
        app = SimpleTTRPGApp(config)
        app.mainloop()
        
    except Exception as e:
        messagebox.showerror("Fatal Error", f"Application failed to start: {str(e)}")
        print(f"Error: {e}")

if __name__ == "__main__":
    main()

