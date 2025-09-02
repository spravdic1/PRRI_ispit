#!/usr/bin/env python3
"""
TTRPG Game Master LLM System
Real LLM integration for generating game content including:
- Character names and backgrounds
- Narrative descriptions
- Automated dialogues
- Random quests and events
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import json
import requests
import threading
from datetime import datetime
import random

class AIChatWindow:
    def __init__(self, parent):
        self.parent = parent
        self.window = tk.Toplevel(parent)
        self.window.title("AI Chat")
        self.window.geometry("900x700")
        self.window.resizable(True, True)
        
        self.api_key = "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"
        
        self.api_url = "https://api.openai.com/v1/responses"
        
        self.chat_history = []
        
        self.create_widgets()
        self.center_window()
        
        self.message_input.focus()
        
    def create_widgets(self):
        main_frame = tk.Frame(self.window, bg='#1a1a2e')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        title_label = tk.Label(
            main_frame,
            text="AI Chat",
            font=("Segoe UI", 18, "bold"),
            bg='#1a1a2e',
            fg='#8b5cf6'
        )
        title_label.pack(pady=(0, 20))
        
        history_frame = tk.LabelFrame(
            main_frame, 
            text="💬 Chat Povijest", 
            bg='#1a1a2e',
            fg='#ffffff',
            font=("Segoe UI", 12, "bold")
        )
        history_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        self.chat_display = scrolledtext.ScrolledText(
            history_frame,
            wrap=tk.WORD,
            height=25,
            font=("Segoe UI", 10),
            bg='#0f3460',
            fg='#ffffff',
            insertbackground='#3b82f6',
            selectbackground='#8b5cf6',
            selectforeground='#ffffff',
            relief=tk.FLAT,
            borderwidth=2
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        input_frame = tk.Frame(main_frame, bg='#1a1a2e')
        input_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.message_input = tk.Entry(
            input_frame,
            font=("Segoe UI", 12),
            bg='#0f3460',
            fg='#ffffff',
            insertbackground='#3b82f6',
            relief=tk.FLAT,
            borderwidth=2
        )
        self.message_input.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 15))
        self.message_input.bind("<Return>", self.send_message)
        
        self.send_button = tk.Button(
            input_frame,
            text="📤 Pošalji",
            font=("Segoe UI", 11, "bold"),
            bg='#8b5cf6',
            fg='#ffffff',
            activebackground='#3b82f6',
            activeforeground='#ffffff',
            relief=tk.FLAT,
            borderwidth=0,
            padx=20,
            pady=8,
            cursor="hand2",
            command=self.send_message
        )
        self.send_button.pack(side=tk.RIGHT)
        
        self.status_var = tk.StringVar()
        self.status_var.set("✅ Spreman za chat")
        status_bar = tk.Label(
            main_frame,
            textvariable=self.status_var,
            font=("Segoe UI", 10),
            bg='#16213e',
            fg='#cccccc',
            relief=tk.SUNKEN,
            anchor=tk.W,
            padx=10,
            pady=5
        )
        status_bar.pack(fill=tk.X)
        
        self.add_ai_message("👋 Pozdrav! Ja sam vaš AI asistent. Možete me pitati bilo što - o TTRPG igrama, životu, znanosti, ili bilo kojoj drugoj temi. Kako vam mogu pomoći danas?")
        
    def center_window(self):
        """Centrira prozor na ekranu"""
        self.window.update_idletasks()
        width = self.window.winfo_width()
        height = self.window.winfo_height()
        x = (self.window.winfo_screenwidth() // 2) - (width // 2)
        y = (self.window.winfo_screenheight() // 2) - (height // 2)
        self.window.geometry(f"{width}x{height}+{x}+{y}")
        
    def send_message(self, event=None):
        """Šalje poruku AI-u"""
        message = self.message_input.get().strip()
        if not message:
            return
            
        self.add_user_message(message)
        self.message_input.delete(0, tk.END)
        
        self.status_var.set("🤔 AI razmišlja...")
        self.send_button.config(state="disabled", bg='#0f3460')
        
        threading.Thread(target=self.get_ai_response, args=(message,), daemon=True).start()
        
    def get_ai_response(self, user_message):
        """Dohvaća odgovor od AI-a koristeći OpenAI Responses API s fallback-om"""
        try:
            ai_message = self._openai_responses_reply(user_message)
            
            self.chat_history.append({"role": "user", "content": user_message})
            self.chat_history.append({"role": "assistant", "content": ai_message})
            
            self.window.after(0, lambda: self.add_ai_message(ai_message))
            self.window.after(0, lambda: self.status_var.set("✅ Spreman za chat"))
            self.window.after(0, lambda: self.send_button.config(state="normal", bg='#8b5cf6'))
            
        except Exception as e:
            error_msg = f"💥 Greška: {str(e)}"
            self.window.after(0, lambda: self.add_ai_message(error_msg))
            self.window.after(0, lambda: self.status_var.set("❌ Greška"))
            self.window.after(0, lambda: self.send_button.config(state="normal", bg='#8b5cf6'))
    
    def _openai_responses_reply(self, user_text):
        """Koristi OpenAI Responses API s fallback-om"""
        try:
            history_text = "\n".join(
                f"{m['role'].capitalize()}: {m['content']}" for m in self.chat_history[-10:]
            )
            full_prompt = history_text + f"\nUser: {user_text}\nAssistant:"
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            data = {
                "model": "gpt-3.5-turbo",
                "input": full_prompt,
                "instructions": "You are a helpful fantasy TTRPG assistant for a Game Master. Keep answers concise and actionable. Use Croatian when appropriate."
            }
            
            response = requests.post(
                self.api_url,
                headers=headers,
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("output_text", "Nisam dobio odgovor od AI-a.")
                
            elif response.status_code == 429 or "insufficient_quota" in response.text:
                return ("🔄 (Nema dostupnih API kredita. Prelazim na offline način rada.)\n\n" + 
                       self._stub_reply(user_text))
            else:
                return f"🔄 (Greška API-ja: {response.status_code}. Prelazim na offline način rada.)\n\n" + self._stub_reply(user_text)
                
        except Exception as e:
            return f"🔄 (Greška mreže. Prelazim na offline način rada.)\n\n" + self._stub_reply(user_text)
    
    def _stub_reply(self, user_text):
        """Offline fallback - pametni odgovori bez API-ja"""
        user_text_l = user_text.lower().strip()
        
        if "ime" in user_text_l or "name" in user_text_l or "lik" in user_text_l:
            names = ['Valdris', 'Isolde', 'Grimtooth', 'Aria', 'Shadowbane', 'Frostwind', 'Emberheart', 'Stormcaller', 'Nightwhisper', 'Ironfist', 'Crystalweaver', 'Thunderhoof']
            return f"**Predlažem ime:** {random.choice(names)}"
            
        if "zad" in user_text_l or "quest" in user_text_l or "misija" in user_text_l:
            quests = [
                "**Zadatak:** Spasite selo od noćnih stvorenja koja se pojavljuju iz magle.",
                "**Zadatak:** Dohvatite ukradenu krunu iz utvrde na vrhu planine.",
                "**Zadatak:** Zaustavite ritual koji otvara portal u podzemlje.",
                "**Zadatak:** Pronađite izgubljeni artefakt u drevnim ruševinama.",
                "**Zadatak:** Zaštitite karavanu od bandita na opasnom putu.",
                "**Zadatak:** Riješite misteriju nestalih seljana u punini mjeseca.",
                "**Zadatak:** Ugasite požar koji je zapalio čarobnu šumu.",
                "**Zadatak:** Pronađite izvor kletve koja je obuzela grad."
            ]
            return random.choice(quests)
            
        if "dijalog" in user_text_l or "dialogue" in user_text_l or "razgovor" in user_text_l:
            dialogues = [
                "**Gradonačelnik:** 'Grad je u opasnosti, putnici.'\n**Igrač:** 'Što se događa?'\n**Gradonačelnik:** 'Mračne sile su se probudile.'",
                "**Stara vještica:** 'Vidim da ste prošli kroz mnoge opasnosti.'\n**Igrač:** 'Možete li nam pomoći?'\n**Vještica:** 'Možda... za cijenu.'",
                "**Ratnik:** 'Ovo oružje je prokleto, ali moćno.'\n**Igrač:** 'Je li vrijedno rizika?'\n**Ratnik:** 'To morate sami odlučiti.'",
                "**Mladi princ:** 'Otac mi ne vjeruje da sam spreman.'\n**Igrač:** 'Kako možemo pomoći?'\n**Princ:** 'Dokažite da sam dostojan.'",
                "**Tajnoviti stranac:** 'Tražite ono što je izgubljeno.'\n**Igrač:** 'Kako znate?'\n**Stranac:** 'Vidim to u vašim očima.'"
            ]
            return random.choice(dialogues)
            
        if "opis" in user_text_l or "description" in user_text_l or "scena" in user_text_l:
            descriptions = [
                "**Opis:** Drevna kula se uzdiže iz magle. Kameni zidovi nose tragove drevnih bitaka, a u vjetru se čuje jaukanje duhova.",
                "**Opis:** Mračna šuma krije svoje tajne. Stabla su tako gusta da mjesečina jedva probija krošnje, stvarajući misteriozne sjene.",
                "**Opis:** Ruševine drevnog hrama stoje u tišini. Freske na zidovima pričaju priče o zaboravljenim bogovima i drevnim ratovima.",
                "**Opis:** Stjenovita obala s bijesnim valovima. U daljini se vide planine prekrivene snijegom, a nebo je prekriveno olujnim oblacima.",
                "**Opis:** Planinska staza vodi kroz uske klance. Vjetar huči kroz stijene, a u daljini se čuje krik orlova.",
                "**Opis:** Uličica u starom gradu s visećim lampama. U zraku se osjeća miris začina i starog drveta, a u daljini se čuje glazba.",
                "**Opis:** Bojno polje s ostatcima drevne bitke. Koplja i štitovi leže po tlu, a u zraku se osjeća miris krvi i dima.",
                "**Opis:** Tajnoviti vrt s cvijećem koje svijetli u mraku. Fontana u sredini šapće drevne tajne, a u zraku se osjeća magija."
            ]
            return random.choice(descriptions)
            
        if "pozdrav" in user_text_l or "hello" in user_text_l or "hi" in user_text_l:
            greetings = [
                "Pozdrav, hrabri putniče! Kako vam mogu pomoći danas?",
                "Dobrodošli u svijet TTRPG igara! Što vas zanima?",
                "Salve, junaci! Spreman sam za vaša pitanja o igri.",
                "Pozdrav! Ja sam vaš AI asistent za TTRPG avanture.",
                "Dobrodošli, ratnici! Spreman sam za vaše izazove.",
                "Salve, putnici! Vidim da ste došli po savjet.",
                "Pozdrav, hrabri junaci! Kako vam mogu pomoći?",
                "Dobrodošli u svijet magije i avantura!"
            ]
            return random.choice(greetings)
            
        general_responses = [
            "Recite mi što trebate: ime lika, opis scene, dijalog ili zadatak.",
            "Mogu vam pomoći s imenima likova, opisima scena, dijalozima ili zadacima.",
            "Pokušajte me pitati o: imenu lika, opisu scene, dijalogu ili zadatku.",
            "Pomoći ću vam s TTRPG sadržajem. Što vas zanima?",
            "Spreman sam za vaše TTRPG potrebe. Što trebate?",
            "Mogu vam pomoći s likovima, scenama i zadacima. Što vas zanima?",
            "Recite mi što trebate za vašu TTRPG sesiju.",
            "Spreman sam za vaša pitanja o TTRPG igrama."
        ]
        return random.choice(general_responses)
    
    def add_user_message(self, message):
        """Dodaje korisničku poruku u chat"""
        timestamp = datetime.now().strftime("%H:%M")
        display_message = f"[{timestamp}] Vi: {message}\n\n"
        
        self.chat_display.insert(tk.END, display_message)
        self.chat_display.see(tk.END)
        
        start = self.chat_display.index("end-3l")
        end = self.chat_display.index("end-1l")
        self.chat_display.tag_add("user", start, end)
        self.chat_display.tag_config("user", foreground='#3b82f6', font=("Segoe UI", 10, "bold"))
    
    def add_ai_message(self, message):
        """Dodaje AI odgovor u chat"""
        timestamp = datetime.now().strftime("%H:%M")
        display_message = f"[{timestamp}] AI: {message}\n\n"
        
        self.chat_display.insert(tk.END, display_message)
        self.chat_display.see(tk.END)
        
        start = self.chat_display.index("end-3l")
        end = self.chat_display.index("end-1l")
        self.chat_display.tag_add("ai", start, end)
        self.chat_display.tag_config("ai", foreground='#8b5cf6', font=("Segoe UI", 10, "bold"))
    
    def on_closing(self):
        """Zatvara chat prozor"""
        self.window.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    
    chat_window = AIChatWindow(root)
    chat_window.window.protocol("WM_DELETE_WINDOW", chat_window.on_closing)
    
    root.mainloop()
