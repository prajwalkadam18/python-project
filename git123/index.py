import customtkinter as ctk
import random
import time
import threading

# -------------------------------
# 🎮 GAME VARIABLES
# -------------------------------
choices = ["Rock", "Paper", "Scissors"]
player_score = 0
computer_score = 0
round_number = 1
total_rounds = 5       # Default
total_attempts = 0

# -------------------------------
# 💡 DIFFICULTY-BASED COMPUTER AI
# -------------------------------
def computer_ai(player_choice, level):
    win_map = {"Rock": "Paper", "Paper": "Scissors", "Scissors": "Rock"}      # computer wins
    lose_map = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}     # computer loses

    if level == "Easy":
        return random.choice(choices)

    if level == "Medium":
        return random.choices(
            [win_map[player_choice], lose_map[player_choice], random.choice(choices)],
            weights=[0.4, 0.3, 0.3]
        )[0]

    if level == "Hard":
        return random.choices(
            [win_map[player_choice], random.choice(choices), lose_map[player_choice]],
            weights=[0.8, 0.15, 0.05]
        )[0]

# -------------------------------
# 🧠 GAME LOGIC
# -------------------------------
def decide_winner(player, computer):
    if player == computer:
        return "Draw"
    elif (player == "Rock" and computer == "Scissors") or \
         (player == "Paper" and computer == "Rock") or \
         (player == "Scissors" and computer == "Paper"):
        return "Player"
    else:
        return "Computer"

# -------------------------------
# ⚙ PLAY FUNCTION
# -------------------------------
def play(choice):
    global player_score, computer_score, round_number, total_attempts, total_rounds

    if round_number > total_rounds:
        result_label.configure(text="🎮 Game Over! Click Reset to play again.")
        return

    def animate_computer_choice():
        global player_score, computer_score, round_number, total_attempts

        result_label.configure(text="🤔 Computer is choosing...")
        root.update()
        time.sleep(0.7)

        level = difficulty_menu.get()
        computer_choice = computer_ai(choice, level)

        result = decide_winner(choice, computer_choice)
        current_round = round_number  # store before incrementing

        computer_label.configure(text=f"Computer chose: {computer_choice}")

        total_attempts += 1

        if result == "Player":
            player_score += 1
            result_label.configure(text="🎉 You Win!", text_color="#4ADE80")
            round_result_text = "You Win"
        elif result == "Computer":
            computer_score += 1
            result_label.configure(text="💻 Computer Wins!", text_color="#F87171")
            round_result_text = "Computer Wins"
        else:
            result_label.configure(text="🤝 Draw!", text_color="#60A5FA")
            round_result_text = "Draw"

        accuracy = (player_score / total_attempts) * 100 if total_attempts else 0

        # Update labels
        score_label.configure(text=f"🏆 Score → You: {player_score} | Computer: {computer_score}")
        round_label.configure(text=f"📅 Round: {round_number}/{total_rounds}")
        accuracy_label.configure(text=f"🎯 Accuracy: {accuracy:.1f}%")

        # 🔹 Update Match Summary (Result Section)
        summary_line = (
            f"Round {current_round}: You → {choice}, "
            f"Computer → {computer_choice} → {round_result_text}\n"
        )
        history_textbox.configure(state="normal")
        history_textbox.insert("end", summary_line)
        history_textbox.see("end")
        history_textbox.configure(state="disabled")

        # Next round
        round_number += 1

        # End of match summary
        if round_number > total_rounds:
            if player_score > computer_score:
                final_msg = "🏆 You win the match!"
                color = "#22C55E"
            elif computer_score > player_score:
                final_msg = "💻 Computer wins the match!"
                color = "#EF4444"
            else:
                final_msg = "🤝 The match is a Tie!"
                color = "#60A5FA"

            result_label.configure(text=final_msg, text_color=color)
            history_textbox.configure(state="normal")
            history_textbox.insert("end", f"\nFinal Result: {final_msg}\n")
            history_textbox.see("end")
            history_textbox.configure(state="disabled")

    threading.Thread(target=animate_computer_choice).start()

# -------------------------------
# 🔁 RESET FUNCTION
# -------------------------------
def reset_game():
    global player_score, computer_score, round_number, total_attempts, total_rounds

    player_score = 0
    computer_score = 0
    round_number = 1
    total_attempts = 0
    total_rounds = int(round_menu.get())

    result_label.configure(text="Make your move!", text_color="white")
    score_label.configure(text="🏆 Score → You: 0 | Computer: 0")
    round_label.configure(text=f"📅 Round: 1/{total_rounds}")
    accuracy_label.configure(text="🎯 Accuracy: 0.0%")
    computer_label.configure(text="")

    # Clear history textbox
    history_textbox.configure(state="normal")
    history_textbox.delete("1.0", "end")
    history_textbox.insert("end", "Match Summary will appear here...\n")
    history_textbox.configure(state="disabled")

# -------------------------------
# ℹ HOW TO PLAY POPUP
# -------------------------------
def show_instructions():
    popup = ctk.CTkToplevel(root)
    popup.title("How to Play")
    popup.geometry("380x420")

    info = (
        "📝 HOW TO PLAY\n\n"
        "⿡ Select the number of rounds at the top\n"
        "   → 5, 10 or 20 rounds.\n\n"
        "⿢ Choose Difficulty:\n"
        "   • Easy  – Computer plays randomly.\n"
        "   • Medium – Sometimes plays smart.\n"
        "   • Hard – Mostly tries to beat you.\n\n"
        "⿣ Click on Rock, Paper or Scissors.\n"
        "   • Rock beats Scissors\n"
        "   • Paper beats Rock\n"
        "   • Scissors beat Paper\n\n"
        "⿤ Watch the dashboard:\n"
        "   • Round number\n"
        "   • Score (You vs Computer)\n"
        "   • Accuracy → % of rounds you won\n\n"
        "⿥ Check '📊 Match Summary' box:\n"
        "   • Shows result of every round\n"
        "   • Your choice, Computer's choice\n"
        "   • Who won each round\n\n"
        "🎯 Goal: Win more rounds than the Computer!"
    )

    label = ctk.CTkLabel(popup, text=info, font=("Arial", 13), wraplength=350, justify="left")
    label.pack(pady=20, padx=10)

# -------------------------------
# 🎨 GUI DESIGN
# -------------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

root = ctk.CTk()
root.title("🎮 Rock–Paper–Scissors")
root.geometry("540x780")

# --- Title ---
title_label = ctk.CTkLabel(root, text="🪨📄✂ Rock Paper Scissors", font=("Arial Rounded MT Bold", 24))
title_label.pack(pady=20)

# --- Settings Frame ---
settings = ctk.CTkFrame(root)
settings.pack(pady=5)

ctk.CTkLabel(settings, text="Select Rounds:", font=("Arial", 14)).grid(row=0, column=0, padx=10, pady=10)
round_menu = ctk.CTkComboBox(settings, values=["5", "10", "20"], width=80)
round_menu.grid(row=0, column=1, padx=10, pady=10)
round_menu.set("5")

ctk.CTkLabel(settings, text="Difficulty:", font=("Arial", 14)).grid(row=0, column=2, padx=10, pady=10)
difficulty_menu = ctk.CTkComboBox(settings, values=["Easy", "Medium", "Hard"], width=100)
difficulty_menu.grid(row=0, column=3, padx=10, pady=10)
difficulty_menu.set("Easy")

# --- Dashboard Labels ---
result_label = ctk.CTkLabel(root, text="Make your move!", font=("Arial", 16))
result_label.pack(pady=10)

round_label = ctk.CTkLabel(root, text=f"📅 Round: {round_number}/{total_rounds}", font=("Arial", 14))
round_label.pack(pady=5)

score_label = ctk.CTkLabel(root, text="🏆 Score → You: 0 | Computer: 0", font=("Arial", 14))
score_label.pack(pady=5)

accuracy_label = ctk.CTkLabel(root, text="🎯 Accuracy: 0.0%", font=("Arial", 14))
accuracy_label.pack(pady=5)

computer_label = ctk.CTkLabel(root, text="", font=("Arial Italic", 14))
computer_label.pack(pady=10)

# --- Buttons Frame ---
button_frame = ctk.CTkFrame(root)
button_frame.pack(pady=20)

rock_btn = ctk.CTkButton(button_frame, text="🪨 Rock", width=120, height=50,
                         fg_color="#38BDF8", hover_color="#0284C7",
                         font=("Arial", 14, "bold"),
                         command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = ctk.CTkButton(button_frame, text="📄 Paper", width=120, height=50,
                          fg_color="#FACC15", hover_color="#CA8A04",
                          font=("Arial", 14, "bold"),
                          command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = ctk.CTkButton(button_frame, text="✂ Scissors", width=120, height=50,
                             fg_color="#F87171", hover_color="#DC2626",
                             font=("Arial", 14, "bold"),
                             command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=10)

# --- Reset & Help Buttons ---
reset_btn = ctk.CTkButton(root, text="🔁 Reset Game", fg_color="#22C55E",
                          hover_color="#15803D",
                          font=("Arial", 14, "bold"),
                          width=160, height=40, command=reset_game)
reset_btn.pack(pady=10)

help_btn = ctk.CTkButton(root, text="ℹ How to Play", fg_color="#6366F1",
                         hover_color="#4338CA",
                         font=("Arial", 14), width=160,
                         command=show_instructions)
help_btn.pack(pady=5)

# --- Match Summary (Result Section) ---
summary_label = ctk.CTkLabel(root, text="📊 Match Summary (All Rounds)", font=("Arial", 15, "bold"))
summary_label.pack(pady=(15, 5))

history_textbox = ctk.CTkTextbox(root, width=480, height=220, font=("Consolas", 12))
history_textbox.pack(pady=5)
history_textbox.insert("end", "Match Summary will appear here...\n")
history_textbox.configure(state="disabled")

# --- Footer ---
footer = ctk.CTkLabel(root, text="Made by Onkar", font=("Arial", 12))
footer.pack(side="bottom", pady=5)

root.mainloop()
