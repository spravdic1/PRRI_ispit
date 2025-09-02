# Fantasy TTRPG RenPy Script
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
define config.exit_transition = Dissolve(0.2)

# Cover image
image cover = "images/cover.png"

# Characters
define bugman = Character( "Bugman", color="#ffd700" )
define moroa = Character( "Moroa", color="#ffd700" )
define pablo = Character( "Pablo", color="#ffd700" )
image bugman = "images/characters/bugman.png"
image moroa = "images/characters/moroa.png"
image pablo = "images/characters/pablo.png"

# NPCs
define beba_morki_pas = Character( "Beba Morki Pas", color="#e94560" )
define cuvar_bruno = Character( "Cuvar Bruno", color="#e94560" )
define cuvar_luka = Character( "Cuvar Luka", color="#e94560" )
define gospodin_rakovica = Character( "Gospodin Rakovica", color="#e94560" )
define gusar = Character( "Gusar", color="#e94560" )
define konjusar_sarko = Character( "Konjusar Sarko", color="#e94560" )
define konobar_kalamarko_krakovic = Character( "Konobar Kalamarko Krakovic", color="#e94560" )
define kralj_dante = Character( "Kralj Dante", color="#e94560" )
define kraljica_marie = Character( "Kraljica Marie", color="#e94560" )
define kuhar_branko_skockani = Character( "Kuhar Branko Skockani", color="#e94560" )
define mag_iz_dubina = Character( "Mag Iz Dubina", color="#e94560" )
define marina = Character( "Marina", color="#e94560" )
define marina_mala = Character( "Marina Mala", color="#e94560" )
define princ_salvadore = Character( "Princ Salvadore", color="#e94560" )
define princeza_frida = Character( "Princeza Frida", color="#e94560" )
define princeza_rakova = Character( "Princeza Rakova", color="#e94560" )
define profesor_sipa_tintic = Character( "Profesor Sipa Tintic", color="#e94560" )
define puz_kadrinalac = Character( "Puz Kadrinalac", color="#e94560" )
define snorkijevac_joja = Character( "Snorkijevac Joja", color="#e94560" )
define snorkijevac_ratko = Character( "Snorkijevac Ratko", color="#e94560" )
define snorkijevac_zarko = Character( "Snorkijevac Zarko", color="#e94560" )
define snorkijevac_zivko = Character( "Snorkijevac Zivko", color="#e94560" )
define vegimal1 = Character( "Vegimal1", color="#e94560" )
define vegimal2 = Character( "Vegimal2", color="#e94560" )
define vegimal3 = Character( "Vegimal3", color="#e94560" )
define vegimal4 = Character( "Vegimal4", color="#e94560" )
define vegimals13 = Character( "Vegimals13", color="#e94560" )
define vegimals24 = Character( "Vegimals24", color="#e94560" )
define zig = Character( "Zig", color="#e94560" )
define zig_mali = Character( "Zig Mali", color="#e94560" )
image beba_morki_pas = "images/npcs/beba_morki_pas.png"
image cuvar_bruno = "images/npcs/cuvar_bruno.png"
image cuvar_luka = "images/npcs/cuvar_luka.png"
image gospodin_rakovica = "images/npcs/gospodin_rakovica.png"
image gusar = "images/npcs/gusar.png"
image konjusar_sarko = "images/npcs/konjusar_sarko.png"
image konobar_kalamarko_krakovic = "images/npcs/konobar_kalamarko_krakovic.png"
image kralj_dante = "images/npcs/kralj_dante.png"
image kraljica_marie = "images/npcs/kraljica_marie.png"
image kuhar_branko_skockani = "images/npcs/kuhar_branko_skockani.png"
image mag_iz_dubina = "images/npcs/mag_iz_dubina.png"
image marina = "images/npcs/marina.png"
image marina_mala = "images/npcs/marina_mala.png"
image princ_salvadore = "images/npcs/princ_salvadore.png"
image princeza_frida = "images/npcs/princeza_frida.png"
image princeza_rakova = "images/npcs/princeza_rakova.png"
image profesor_sipa_tintic = "images/npcs/profesor_sipa_tintic.png"
image puz_kadrinalac = "images/npcs/puz_kadrinalac.png"
image snorkijevac_joja = "images/npcs/snorkijevac_joja.png"
image snorkijevac_ratko = "images/npcs/snorkijevac_ratko.png"
image snorkijevac_zarko = "images/npcs/snorkijevac_zarko.png"
image snorkijevac_zivko = "images/npcs/snorkijevac_zivko.png"
image vegimal1 = "images/npcs/vegimal1.png"
image vegimal2 = "images/npcs/vegimal2.png"
image vegimal3 = "images/npcs/vegimal3.png"
image vegimal4 = "images/npcs/vegimal4.png"
image vegimals13 = "images/npcs/vegimals13.png"
image vegimals24 = "images/npcs/vegimals24.png"
image zig = "images/npcs/zig.png"
image zig_mali = "images/npcs/zig_mali.png"

# Backgrounds
image brod = "images/locations/brod.png"
image dvor = "images/locations/dvor.png"
image fridina_soba = "images/locations/fridina_soba.png"
image glavni_trg = "images/locations/glavni_trg.png"
image grad_topla_vodica = "images/locations/grad_topla_vodica.png"
image hram = "images/locations/hram.png"
image knjiznica = "images/locations/knjiznica.png"
image konjusnice = "images/locations/konjusnice.png"
image krcma = "images/locations/krcma.png"
image nastamba_maga = "images/locations/nastamba_maga.png"
image pablova_soba = "images/locations/pablova_soba.png"
image pecina_hobotnice = "images/locations/pecina_hobotnice.png"
image prokleti_gusari = "images/locations/prokleti_gusari.png"
image unutar_puza = "images/locations/unutar_puza.png"
image vatreno_gorje = "images/locations/vatreno_gorje.png"
image vijecnica = "images/locations/vijecnica.png"
image vodoskok_snorkijevci = "images/locations/vodoskok_snorkijevci.png"
image zeljezarija = "images/locations/zeljezarija.png"
image zemlja_rakova = "images/locations/zemlja_rakova.png"

# Enhanced Audio System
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
    key "K_m" action [ Function( stop_background_music ) ]
# Enhanced Scene Management System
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
        return scene_id.replace("_", " ").title()
# Enhanced Character Management System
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
            cshw.remove(char_name)
# Main Game Flow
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
    $ renpy.pause()

# SCENE LABELS

label brod:
    $ cscn = "brod"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene brod
    $ renpy.notify("Scene: Brod")
    jump next

label dvor:
    $ cscn = "dvor"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene dvor
    $ renpy.notify("Scene: Dvor")
    jump next

label fridina_soba:
    $ cscn = "fridina_soba"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene fridina_soba
    $ renpy.notify("Scene: Fridina Soba")
    jump next

label glavni_trg:
    $ cscn = "glavni_trg"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene glavni_trg
    $ renpy.notify("Scene: Glavni Trg")
    jump next

label grad_topla_vodica:
    $ cscn = "grad_topla_vodica"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene grad_topla_vodica
    $ renpy.notify("Scene: Grad Topla Vodica")
    jump next

label hram:
    $ cscn = "hram"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene hram
    $ renpy.notify("Scene: Hram")
    jump next

label knjiznica:
    $ cscn = "knjiznica"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene knjiznica
    $ renpy.notify("Scene: Knjiznica")
    jump next

label konjusnice:
    $ cscn = "konjusnice"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene konjusnice
    $ renpy.notify("Scene: Konjusnice")
    jump next

label krcma:
    $ cscn = "krcma"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene krcma
    $ renpy.notify("Scene: Krcma")
    jump next

label nastamba_maga:
    $ cscn = "nastamba_maga"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene nastamba_maga
    $ renpy.notify("Scene: Nastamba Maga")
    jump next

label pablova_soba:
    $ cscn = "pablova_soba"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene pablova_soba
    $ renpy.notify("Scene: Pablova Soba")
    jump next

label pecina_hobotnice:
    $ cscn = "pecina_hobotnice"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene pecina_hobotnice
    $ renpy.notify("Scene: Pecina Hobotnice")
    jump next

label prokleti_gusari:
    $ cscn = "prokleti_gusari"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene prokleti_gusari
    $ renpy.notify("Scene: Prokleti Gusari")
    jump next

label unutar_puza:
    $ cscn = "unutar_puza"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene unutar_puza
    $ renpy.notify("Scene: Unutar Puza")
    jump next

label vatreno_gorje:
    $ cscn = "vatreno_gorje"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene vatreno_gorje
    $ renpy.notify("Scene: Vatreno Gorje")
    jump next

label vijecnica:
    $ cscn = "vijecnica"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene vijecnica
    $ renpy.notify("Scene: Vijecnica")
    jump next

label vodoskok_snorkijevci:
    $ cscn = "vodoskok_snorkijevci"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene vodoskok_snorkijevci
    $ renpy.notify("Scene: Vodoskok Snorkijevci")
    jump next

label zeljezarija:
    $ cscn = "zeljezarija"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene zeljezarija
    $ renpy.notify("Scene: Zeljezarija")
    jump next

label zemlja_rakova:
    $ cscn = "zemlja_rakova"
    $ pos = 0
    $ cshw = [ "", "", "" ]
    scene zemlja_rakova
    $ renpy.notify("Scene: Zemlja Rakova")
    jump next



# CHARACTER AND NPC LABELS

label bugman:
    $ cshw[ pos ] = "bugman"
    if pos == 0:
        show bugman at truecenter with dissolve
    elif pos == 1:
        show bugman at right with moveinright
    elif pos == 2:
        show bugman at left with moveinleft
    else:
        show bugman with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Bugman")
    jump next

label moroa:
    $ cshw[ pos ] = "moroa"
    if pos == 0:
        show moroa at truecenter with dissolve
    elif pos == 1:
        show moroa at right with moveinright
    elif pos == 2:
        show moroa at left with moveinleft
    else:
        show moroa with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Moroa")
    jump next

label pablo:
    $ cshw[ pos ] = "pablo"
    if pos == 0:
        show pablo at truecenter with dissolve
    elif pos == 1:
        show pablo at right with moveinright
    elif pos == 2:
        show pablo at left with moveinleft
    else:
        show pablo with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Pablo")
    jump next

label beba_morki_pas:
    $ cshw[ pos ] = "beba_morki_pas"
    if pos == 0:
        show beba_morki_pas at truecenter with dissolve
    elif pos == 1:
        show beba_morki_pas at right with moveinright
    elif pos == 2:
        show beba_morki_pas at left with moveinleft
    else:
        show beba_morki_pas with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Beba Morki Pas")
    jump next

label cuvar_bruno:
    $ cshw[ pos ] = "cuvar_bruno"
    if pos == 0:
        show cuvar_bruno at truecenter with dissolve
    elif pos == 1:
        show cuvar_bruno at right with moveinright
    elif pos == 2:
        show cuvar_bruno at left with moveinleft
    else:
        show cuvar_bruno with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Cuvar Bruno")
    jump next

label cuvar_luka:
    $ cshw[ pos ] = "cuvar_luka"
    if pos == 0:
        show cuvar_luka at truecenter with dissolve
    elif pos == 1:
        show cuvar_luka at right with moveinright
    elif pos == 2:
        show cuvar_luka at left with moveinleft
    else:
        show cuvar_luka with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Cuvar Luka")
    jump next

label gospodin_rakovica:
    $ cshw[ pos ] = "gospodin_rakovica"
    if pos == 0:
        show gospodin_rakovica at truecenter with dissolve
    elif pos == 1:
        show gospodin_rakovica at right with moveinright
    elif pos == 2:
        show gospodin_rakovica at left with moveinleft
    else:
        show gospodin_rakovica with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Gospodin Rakovica")
    jump next

label gusar:
    $ cshw[ pos ] = "gusar"
    if pos == 0:
        show gusar at truecenter with dissolve
    elif pos == 1:
        show gusar at right with moveinright
    elif pos == 2:
        show gusar at left with moveinleft
    else:
        show gusar with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Gusar")
    jump next

label konjusar_sarko:
    $ cshw[ pos ] = "konjusar_sarko"
    if pos == 0:
        show konjusar_sarko at truecenter with dissolve
    elif pos == 1:
        show konjusar_sarko at right with moveinright
    elif pos == 2:
        show konjusar_sarko at left with moveinleft
    else:
        show konjusar_sarko with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Konjusar Sarko")
    jump next

label konobar_kalamarko_krakovic:
    $ cshw[ pos ] = "konobar_kalamarko_krakovic"
    if pos == 0:
        show konobar_kalamarko_krakovic at truecenter with dissolve
    elif pos == 1:
        show konobar_kalamarko_krakovic at right with moveinright
    elif pos == 2:
        show konobar_kalamarko_krakovic at left with moveinleft
    else:
        show konobar_kalamarko_krakovic with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Konobar Kalamarko Krakovic")
    jump next

label kralj_dante:
    $ cshw[ pos ] = "kralj_dante"
    if pos == 0:
        show kralj_dante at truecenter with dissolve
    elif pos == 1:
        show kralj_dante at right with moveinright
    elif pos == 2:
        show kralj_dante at left with moveinleft
    else:
        show kralj_dante with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Kralj Dante")
    jump next

label kraljica_marie:
    $ cshw[ pos ] = "kraljica_marie"
    if pos == 0:
        show kraljica_marie at truecenter with dissolve
    elif pos == 1:
        show kraljica_marie at right with moveinright
    elif pos == 2:
        show kraljica_marie at left with moveinleft
    else:
        show kraljica_marie with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Kraljica Marie")
    jump next

label kuhar_branko_skockani:
    $ cshw[ pos ] = "kuhar_branko_skockani"
    if pos == 0:
        show kuhar_branko_skockani at truecenter with dissolve
    elif pos == 1:
        show kuhar_branko_skockani at right with moveinright
    elif pos == 2:
        show kuhar_branko_skockani at left with moveinleft
    else:
        show kuhar_branko_skockani with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Kuhar Branko Skockani")
    jump next

label mag_iz_dubina:
    $ cshw[ pos ] = "mag_iz_dubina"
    if pos == 0:
        show mag_iz_dubina at truecenter with dissolve
    elif pos == 1:
        show mag_iz_dubina at right with moveinright
    elif pos == 2:
        show mag_iz_dubina at left with moveinleft
    else:
        show mag_iz_dubina with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Mag Iz Dubina")
    jump next

label marina:
    $ cshw[ pos ] = "marina"
    if pos == 0:
        show marina at truecenter with dissolve
    elif pos == 1:
        show marina at right with moveinright
    elif pos == 2:
        show marina at left with moveinleft
    else:
        show marina with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Marina")
    jump next

label marina_mala:
    $ cshw[ pos ] = "marina_mala"
    if pos == 0:
        show marina_mala at truecenter with dissolve
    elif pos == 1:
        show marina_mala at right with moveinright
    elif pos == 2:
        show marina_mala at left with moveinleft
    else:
        show marina_mala with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Marina Mala")
    jump next

label princ_salvadore:
    $ cshw[ pos ] = "princ_salvadore"
    if pos == 0:
        show princ_salvadore at truecenter with dissolve
    elif pos == 1:
        show princ_salvadore at right with moveinright
    elif pos == 2:
        show princ_salvadore at left with moveinleft
    else:
        show princ_salvadore with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Princ Salvadore")
    jump next

label princeza_frida:
    $ cshw[ pos ] = "princeza_frida"
    if pos == 0:
        show princeza_frida at truecenter with dissolve
    elif pos == 1:
        show princeza_frida at right with moveinright
    elif pos == 2:
        show princeza_frida at left with moveinleft
    else:
        show princeza_frida with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Princeza Frida")
    jump next

label princeza_rakova:
    $ cshw[ pos ] = "princeza_rakova"
    if pos == 0:
        show princeza_rakova at truecenter with dissolve
    elif pos == 1:
        show princeza_rakova at right with moveinright
    elif pos == 2:
        show princeza_rakova at left with moveinleft
    else:
        show princeza_rakova with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Princeza Rakova")
    jump next

label profesor_sipa_tintic:
    $ cshw[ pos ] = "profesor_sipa_tintic"
    if pos == 0:
        show profesor_sipa_tintic at truecenter with dissolve
    elif pos == 1:
        show profesor_sipa_tintic at right with moveinright
    elif pos == 2:
        show profesor_sipa_tintic at left with moveinleft
    else:
        show profesor_sipa_tintic with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Profesor Sipa Tintic")
    jump next

label puz_kadrinalac:
    $ cshw[ pos ] = "puz_kadrinalac"
    if pos == 0:
        show puz_kadrinalac at truecenter with dissolve
    elif pos == 1:
        show puz_kadrinalac at right with moveinright
    elif pos == 2:
        show puz_kadrinalac at left with moveinleft
    else:
        show puz_kadrinalac with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Puz Kadrinalac")
    jump next

label snorkijevac_joja:
    $ cshw[ pos ] = "snorkijevac_joja"
    if pos == 0:
        show snorkijevac_joja at truecenter with dissolve
    elif pos == 1:
        show snorkijevac_joja at right with moveinright
    elif pos == 2:
        show snorkijevac_joja at left with moveinleft
    else:
        show snorkijevac_joja with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Snorkijevac Joja")
    jump next

label snorkijevac_ratko:
    $ cshw[ pos ] = "snorkijevac_ratko"
    if pos == 0:
        show snorkijevac_ratko at truecenter with dissolve
    elif pos == 1:
        show snorkijevac_ratko at right with moveinright
    elif pos == 2:
        show snorkijevac_ratko at left with moveinleft
    else:
        show snorkijevac_ratko with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Snorkijevac Ratko")
    jump next

label snorkijevac_zarko:
    $ cshw[ pos ] = "snorkijevac_zarko"
    if pos == 0:
        show snorkijevac_zarko at truecenter with dissolve
    elif pos == 1:
        show snorkijevac_zarko at right with moveinright
    elif pos == 2:
        show snorkijevac_zarko at left with moveinleft
    else:
        show snorkijevac_zarko with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Snorkijevac Zarko")
    jump next

label snorkijevac_zivko:
    $ cshw[ pos ] = "snorkijevac_zivko"
    if pos == 0:
        show snorkijevac_zivko at truecenter with dissolve
    elif pos == 1:
        show snorkijevac_zivko at right with moveinright
    elif pos == 2:
        show snorkijevac_zivko at left with moveinleft
    else:
        show snorkijevac_zivko with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Snorkijevac Zivko")
    jump next

label vegimal1:
    $ cshw[ pos ] = "vegimal1"
    if pos == 0:
        show vegimal1 at truecenter with dissolve
    elif pos == 1:
        show vegimal1 at right with moveinright
    elif pos == 2:
        show vegimal1 at left with moveinleft
    else:
        show vegimal1 with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Vegimal1")
    jump next

label vegimal2:
    $ cshw[ pos ] = "vegimal2"
    if pos == 0:
        show vegimal2 at truecenter with dissolve
    elif pos == 1:
        show vegimal2 at right with moveinright
    elif pos == 2:
        show vegimal2 at left with moveinleft
    else:
        show vegimal2 with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Vegimal2")
    jump next

label vegimal3:
    $ cshw[ pos ] = "vegimal3"
    if pos == 0:
        show vegimal3 at truecenter with dissolve
    elif pos == 1:
        show vegimal3 at right with moveinright
    elif pos == 2:
        show vegimal3 at left with moveinleft
    else:
        show vegimal3 with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Vegimal3")
    jump next

label vegimal4:
    $ cshw[ pos ] = "vegimal4"
    if pos == 0:
        show vegimal4 at truecenter with dissolve
    elif pos == 1:
        show vegimal4 at right with moveinright
    elif pos == 2:
        show vegimal4 at left with moveinleft
    else:
        show vegimal4 with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Vegimal4")
    jump next

label vegimals13:
    $ cshw[ pos ] = "vegimals13"
    if pos == 0:
        show vegimals13 at truecenter with dissolve
    elif pos == 1:
        show vegimals13 at right with moveinright
    elif pos == 2:
        show vegimals13 at left with moveinleft
    else:
        show vegimals13 with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Vegimals13")
    jump next

label vegimals24:
    $ cshw[ pos ] = "vegimals24"
    if pos == 0:
        show vegimals24 at truecenter with dissolve
    elif pos == 1:
        show vegimals24 at right with moveinright
    elif pos == 2:
        show vegimals24 at left with moveinleft
    else:
        show vegimals24 with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Vegimals24")
    jump next

label zig:
    $ cshw[ pos ] = "zig"
    if pos == 0:
        show zig at truecenter with dissolve
    elif pos == 1:
        show zig at right with moveinright
    elif pos == 2:
        show zig at left with moveinleft
    else:
        show zig with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Zig")
    jump next

label zig_mali:
    $ cshw[ pos ] = "zig_mali"
    if pos == 0:
        show zig_mali at truecenter with dissolve
    elif pos == 1:
        show zig_mali at right with moveinright
    elif pos == 2:
        show zig_mali at left with moveinleft
    else:
        show zig_mali with dissolve
    
    $ pos += 1
    $ renpy.notify("Character: Zig Mali")
    jump next



# END LABEL

label end:
    return