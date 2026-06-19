import tkinter as tk
from tkinter import font
import random

class RockPaperScissorGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissor Game")
        self.root.geometry("600x600")
        self.root.configure(bg="#2c3e50")
        
        # Game variables
        self.player_score = 0
        self.computer_score = 0
        self.ties_score = 0
        self.choices = ['rock', 'paper', 'scissor']
        
        # Create GUI elements
        self.create_widgets()
    
    def create_widgets(self):
        # Title
        title_font = font.Font(family="Helvetica", size=24, weight="bold")
        title_label = tk.Label(
            self.root,
            text="Rock Paper Scissor",
            font=title_font,
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        title_label.pack(pady=20)
        
        # Score frame
        score_frame = tk.Frame(self.root, bg="#2c3e50")
        score_frame.pack(pady=10)
        
        score_font = font.Font(family="Helvetica", size=14, weight="bold")
        
        tk.Label(
            score_frame,
            text="Your Score:",
            font=score_font,
            bg="#2c3e50",
            fg="#ecf0f1"
        ).pack(side=tk.LEFT, padx=15)
        
        self.player_score_label = tk.Label(
            score_frame,
            text="0",
            font=score_font,
            bg="#2c3e50",
            fg="#27ae60"
        )
        self.player_score_label.pack(side=tk.LEFT, padx=2.5)
        
        tk.Label(
            score_frame,
            text="|",
            font=score_font,
            bg="#2c3e50",
            fg="#ecf0f1"
        ).pack(side=tk.LEFT, padx=7.5)
        
        tk.Label(
            score_frame,
            text="Computer Score:",
            font=score_font,
            bg="#2c3e50",
            fg="#ecf0f1"
        ).pack(side=tk.LEFT, padx=15)
        
        self.computer_score_label = tk.Label(
            score_frame,
            text="0",
            font=score_font,
            bg="#2c3e50",
            fg="#e74c3c"
        )
        self.computer_score_label.pack(side=tk.LEFT, padx=2.5)

        tk.Label(
            score_frame,
            text="|",
            font=score_font,
            bg="#2c3e50",
            fg="#ecf0f1"
        ).pack(side=tk.LEFT, padx=7.5)

        tk.Label(
            score_frame,
            text="Ties:",
            font=score_font,
            bg="#2c3e50",
            fg="#ecf0f1"
        ).pack(side=tk.LEFT, padx=15)

        self.ties_score_label = tk.Label(
            score_frame,
            text="0",
            font=score_font,
            bg="#2c3e50",
            fg="#f39c12"
        )
        self.ties_score_label.pack(side=tk.LEFT, padx=2.5)
        
        # Buttons frame
        button_frame = tk.Frame(self.root, bg="#2c3e50")
        button_frame.pack(pady=30)
        
        button_font = font.Font(family="Helvetica", size=12, weight="bold")
        button_style = {
            "font": button_font,
            "width": 12,
            "height": 3,
            "cursor": "hand2",
            "foreground": "#000000"     # font color for buttons
        }
        
        # Rock button
        rock_btn = tk.Button(
            button_frame,
            text="🪨 ROCK",
            command=lambda: self.play("rock"),
            bg="#3498db",
            fg="#ecf0f1",
            activebackground="#2980b9",
            **button_style
        )
        rock_btn.pack(side=tk.LEFT, padx=10)
        
        # Paper button
        paper_btn = tk.Button(
            button_frame,
            text="📄 PAPER",
            command=lambda: self.play("paper"),
            bg="#f39c12",
            fg="#ecf0f1",
            activebackground="#e67e22",
            **button_style
        )
        paper_btn.pack(side=tk.LEFT, padx=10)
        
        # Scissor button
        scissor_btn = tk.Button(
            button_frame,
            text="✂️ SCISSOR",
            command=lambda: self.play("scissor"),
            bg="#9b59b6",
            fg="#ecf0f1",
            activebackground="#8e44ad",
            **button_style
        )
        scissor_btn.pack(side=tk.LEFT, padx=10)
        
        # Results frame
        results_frame = tk.Frame(self.root, bg="#34495e", relief=tk.SUNKEN, bd=2)
        results_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        result_font = font.Font(family="Helvetica", size=12)
        
        tk.Label(
            results_frame,
            text="Your Choice:",
            font=result_font,
            bg="#34495e",
            fg="#ecf0f1"
        ).pack(anchor=tk.W, padx=10, pady=(10, 0))
        
        self.player_choice_label = tk.Label(
            results_frame,
            text="-",
            font=font.Font(family="Helvetica", size=16, weight="bold"),
            bg="#34495e",
            fg="#27ae60"
        )
        self.player_choice_label.pack(anchor=tk.W, padx=10)
        
        tk.Label(
            results_frame,
            text="Computer Choice:",
            font=result_font,
            bg="#34495e",
            fg="#ecf0f1"
        ).pack(anchor=tk.W, padx=10, pady=(10, 0))
        
        self.computer_choice_label = tk.Label(
            results_frame,
            text="-",
            font=font.Font(family="Helvetica", size=16, weight="bold"),
            bg="#34495e",
            fg="#e74c3c"
        )
        self.computer_choice_label.pack(anchor=tk.W, padx=10)
        
        tk.Label(
            results_frame,
            text="Result:",
            font=result_font,
            bg="#34495e",
            fg="#ecf0f1"
        ).pack(anchor=tk.W, padx=10, pady=(10, 0))
        
        self.result_label = tk.Label(
            results_frame,
            text="-",
            font=font.Font(family="Helvetica", size=16, weight="bold"),
            bg="#34495e",
            fg="#f39c12"
        )
        self.result_label.pack(anchor=tk.W, padx=10, pady=(0, 10))
        
        # Control buttons frame
        control_frame = tk.Frame(self.root, bg="#2c3e50")
        control_frame.pack(pady=10)
        
        control_btn_font = font.Font(family="Helvetica", size=10)
        bottom_button_style = {
            "font": control_btn_font,
            "width": 12,
            "height": 2,
            "cursor": "hand1",
            "padx": 15,
            "pady": 8,
            "foreground": "#000000"     # black font color for buttons
        }
        
        reset_btn = tk.Button(
            control_frame,
            text="Reset Score",
            command=self.reset_score,
            bg="#16a085",
            fg="#ecf0f1",
            activebackground="#138d75",
            **bottom_button_style
        )
        reset_btn.pack(side=tk.LEFT, padx=10)
        
        quit_btn = tk.Button(
            control_frame,
            text="Quit",
            command=self.root.quit,
            bg="#c0392b",
            fg="#ecf0f1",
            activebackground="#a93226",
            **bottom_button_style
        )
        quit_btn.pack(side=tk.LEFT, padx=10)
    
    def get_computer_choice(self):
        return random.choice(self.choices)
    
    def determine_winner(self, player_choice, computer_choice):
        if player_choice == computer_choice:
            return 'tie'
        elif (player_choice == 'rock' and computer_choice == 'scissor') or \
             (player_choice == 'paper' and computer_choice == 'rock') or \
             (player_choice == 'scissor' and computer_choice == 'paper'):
            return 'player'
        else:
            return 'computer'
    
    def play(self, player_choice):
        computer_choice = self.get_computer_choice()
        winner = self.determine_winner(player_choice, computer_choice)
        
        # Update labels
        self.player_choice_label.config(text=player_choice.upper())
        self.computer_choice_label.config(text=computer_choice.upper())
        
        # Determine result message and update score
        if winner == 'player':
            result_message = "You Win! 🎉"
            self.result_label.config(text=result_message, fg="#27ae60")
            self.player_score += 1
        elif winner == 'computer':
            result_message = "Computer Wins! 💻"
            self.result_label.config(text=result_message, fg="#e74c3c")
            self.computer_score += 1
        else:
            result_message = "It's a Tie! 🤝"
            self.result_label.config(text=result_message, fg="#f39c12")
            self.ties_score += 1
        
        # Update score labels
        self.player_score_label.config(text=str(self.player_score))
        self.computer_score_label.config(text=str(self.computer_score))
        self.ties_score_label.config(text=str(self.ties_score))
    
    def reset_score(self):
        self.player_score = 0
        self.computer_score = 0
        self.ties_score = 0
        self.player_score_label.config(text="0")
        self.computer_score_label.config(text="0")
        self.player_choice_label.config(text="-")
        self.computer_choice_label.config(text="-")
        self.result_label.config(text="-")

def main():
    root = tk.Tk()
    game = RockPaperScissorGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
