#!/usr/bin/env python3
"""
Therapeutic Chatbot GUI
A professional mental health support interface with evidence-based responses.
Designed to provide compassionate support while encouraging professional help when needed.
"""

import tkinter as tk
from tkinter import scrolledtext, simpledialog, messagebox
import random
from chatbot_nlp import generate_dynamic_response, ConversationMemory
from chatbot_intents import INTENTS


class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Therapeutic Support Companion - Mental Health Chat")
        self.root.geometry("800x680")
        self.root.resizable(True, True)
        self.name = None
        self.memory = ConversationMemory()  # Track conversation for dynamic responses
        
        # Color scheme - professional therapeutic colors
        self.bg_color = "#f8f9fa"
        self.primary_color = "#0d47a1"  # Deep professional blue
        self.accent_color = "#42a5f5"   # Lighter therapeutic blue
        self.user_color = "#1565c0"     # User message blue
        self.bot_color = "#2e7d32"      # Professional green
        self.light_bg = "#e3f2fd"
        self.crisis_color = "#c62828"   # Crisis red
        
        self.root.configure(bg=self.bg_color)
        
        # Ask for user's name
        self.ask_for_name()
        
        # Header frame
        header_frame = tk.Frame(root, bg=self.primary_color, height=90)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame, 
            text="Therapeutic Support Companion",
            font=("Arial", 18, "bold"),
            bg=self.primary_color,
            fg="white"
        )
        title_label.pack(pady=5)
        
        subtitle_label = tk.Label(
            header_frame,
            text="Evidence-based Support | Non-judgmental | Confidential Space",
            font=("Arial", 10),
            bg=self.primary_color,
            fg="#b3e5fc"
        )
        subtitle_label.pack()
        
        disclaimer_label = tk.Label(
            header_frame,
            text="I'm here to listen and support. For crisis situations, contact 988 (Suicide & Crisis Lifeline).",
            font=("Arial", 9, "italic"),
            bg=self.primary_color,
            fg="#ffeb3b"
        )
        disclaimer_label.pack()
        
        # Chat display area
        chat_frame = tk.Frame(root, bg=self.light_bg)
        chat_frame.pack(padx=15, pady=15, fill=tk.BOTH, expand=True)
        
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame, wrap=tk.WORD, state=tk.DISABLED, height=20, width=70,
            bg="white", fg="#333", font=("Arial", 11), relief=tk.FLAT,
            bd=0, highlightthickness=1, highlightcolor=self.accent_color
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for styling
        self.chat_display.tag_config("user_label", foreground=self.user_color, font=("Arial", 11, "bold"))
        self.chat_display.tag_config("user_text", foreground=self.user_color, font=("Arial", 10), lmargin2=20)
        self.chat_display.tag_config("bot_label", foreground=self.bot_color, font=("Arial", 11, "bold"))
        self.chat_display.tag_config("bot_text", foreground=self.bot_color, font=("Arial", 10), lmargin2=20)
        self.chat_display.tag_config("crisis", foreground=self.crisis_color, font=("Arial", 10, "bold"), background="#ffebee", lmargin2=20)
        self.chat_display.tag_config("system", foreground="#95a5a6", font=("Arial", 9, "italic"))
        
        # Input frame
        input_frame = tk.Frame(root, bg=self.bg_color)
        input_frame.pack(padx=15, pady=(0, 15), fill=tk.X)
        
        self.input_field = tk.Entry(
            input_frame, font=("Arial", 12), relief=tk.FLAT, bd=0,
            bg="white", fg="#333", highlightthickness=2, highlightcolor=self.accent_color
        )
        self.input_field.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10), ipady=8)
        self.input_field.bind("<Return>", lambda e: self.send_message())
        self.input_field.focus()
        
        # Button frame
        button_frame = tk.Frame(input_frame, bg=self.bg_color)
        button_frame.pack(side=tk.LEFT)
        
        send_btn = tk.Button(
            button_frame, text="Send", command=self.send_message,
            bg=self.accent_color, fg="white", font=("Arial", 10, "bold"),
            relief=tk.FLAT, padx=15, pady=8, cursor="hand2"
        )
        send_btn.pack(side=tk.LEFT, padx=5)
        
        clear_btn = tk.Button(
            button_frame, text="Clear", command=self.clear_chat,
            bg="#95a5a6", fg="white", font=("Arial", 10, "bold"),
            relief=tk.FLAT, padx=15, pady=8, cursor="hand2"
        )
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        exit_btn = tk.Button(
            button_frame, text="Exit", command=self.exit_chat,
            bg="#7f8c8d", fg="white", font=("Arial", 10, "bold"),
            relief=tk.FLAT, padx=15, pady=8, cursor="hand2"
        )
        exit_btn.pack(side=tk.LEFT, padx=5)
        
        # Initial greeting
        greeting = f"Hello{f', {self.name}' if self.name else ''}! I'm here to listen and support you. Feel free to share what's on your mind."
        self.display_message("Companion", greeting, "bot")
    
    def ask_for_name(self):
        """Ask the user for their name."""
        dialog = simpledialog.askstring(
            "Welcome", 
            "What's your name? (optional - press Cancel to skip)",
            parent=self.root
        )
        self.name = dialog if dialog else None
    
    def display_message(self, sender: str, message: str, tag: str):
        """Add a message to the chat display."""
        self.chat_display.config(state=tk.NORMAL)
        
        if tag == "user":
            self.chat_display.insert(tk.END, "You: ", "user_label")
            self.chat_display.insert(tk.END, f"{message}\n", "user_text")
        elif tag == "bot":
            self.chat_display.insert(tk.END, "Bot: ", "bot_label")
            self.chat_display.insert(tk.END, f"{message}\n", "bot_text")
        else:
            self.chat_display.insert(tk.END, f"{sender}: {message}\n", tag)
        
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)  # Scroll to the bottom
    
    def send_message(self):
        """Send a message and get a therapeutic response."""
        user_input = self.input_field.get().strip()
        self.input_field.delete(0, tk.END)
        
        if not user_input:
            return
        
        # Display user message
        self.display_message("You", user_input, "user")
        
        # Get bot response using dynamic NLP module with conversation memory
        reply, intent = generate_dynamic_response(user_input, self.memory, self.name)
        
        # Handle crisis responses with special formatting
        if intent == "suicidal_crisis":
            self.display_message("Crisis Support", reply, "crisis")
            messagebox.showwarning("Crisis Support", "If you're in immediate danger, please call 911 or go to your nearest emergency room.")
        else:
            self.display_message("Companion", reply, "bot")
        
        # Only exit if user explicitly types exit/quit - not on farewell intent
        # This prevents accidental conversation endings
        if user_input.lower() in ("exit", "quit", "bye bye", "goodbye now", "see you later", "farewell", "talk to you later", "bye"):
            closing = random.choice(INTENTS["farewell"]["responses"])
            self.display_message("Companion", closing, "bot")
            self.root.after(2000, self.root.quit)
    
    def clear_chat(self):
        """Clear the chat display."""
        self.chat_display.config(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.config(state=tk.DISABLED)
    
    def exit_chat(self):
        """Exit the application."""
        if messagebox.askokcancel("Exit", "Are you sure you want to exit?"):
            self.root.quit()


def main():
    root = tk.Tk()
    gui = ChatbotGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
