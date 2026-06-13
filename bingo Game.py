import random
import tkinter as tk
from tkinter import messagebox

def generate_bingo_card():
    bingo_card = {'B': [], 'I': [], 'N': [], 'G': [], 'O': []}
    columns = ['B', 'I', 'N', 'G', 'O']
    number_ranges = {
        'B': range(1, 16),
        'I': range(16, 31),
        'N': range(31, 46),
        'G': range(46, 61),
        'O': range(61, 76)
    }

    # Generate random numbers for each column
    for column in columns:
        bingo_card[column] = random.sample(number_ranges[column], 5)

    # Free space in the center of the 'N' column
    bingo_card['N'][2] = "Free"

    return bingo_card

def display_bingo_card(frame, card):
    for widget in frame.winfo_children():
        widget.destroy()
    
    tk.Label(frame, text="  B     I     N     G     O", font=("Arial", 14)).pack()
    for i in range(5):
        row = [str(card[column][i]).center(5, ' ') for column in card]
        tk.Label(frame, text=" ".join(row), font=("Arial", 12)).pack()

def is_marked(value):
    return value in ('X', 'Free')

def mark_number(card, number):
    for column in card:
        for i in range(5):
            if card[column][i] == number:
                card[column][i] = 'X'
                return True
    return False

def check_bingo(card):
    for i in range(5):
        if all(is_marked(card[column][i]) for column in 'BINGO'):
            return True
    for column in 'BINGO':
        if all(is_marked(card[column][i]) for i in range(5)):
            return True
    if all(is_marked(card['BINGO'[i]][i]) for i in range(5)):
        return True
    if all(is_marked(card['BINGO'[i]][4 - i]) for i in range(5)):
        return True
    return False

def generate_identical_bingo_cards():
    numbers = {
        'B': random.sample(range(1, 16), 5),
        'I': random.sample(range(16, 31), 5),
        'N': random.sample(range(31, 46), 5),
        'G': random.sample(range(46, 61), 5),
        'O': random.sample(range(61, 76), 5)
    }
    numbers['N'][2] = "Free"
    user_card = {key: value[:] for key, value in numbers.items()}
    computer_card = {key: value[:] for key, value in numbers.items()}
    return user_card, computer_card

def get_all_board_numbers(card):
    all_numbers = []
    for column in card:
        for number in card[column]:
            if number != "Free":
                all_numbers.append(number)
    return all_numbers

def game_flow_user_vs_computer():
    game_over = False

    def end_game(message):
        nonlocal game_over
        game_over = True
        messagebox.showinfo("Bingo!", message)
        root.destroy()

    def user_turn():
        if game_over:
            return

        try:
            number = int(number_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter a whole number.")
            return

        if number < 1 or number > 75:
            messagebox.showerror("Error", "Please enter a number from 1 to 75.")
            return

        if number in used_numbers:
            messagebox.showerror("Error", f"Number {number} has already been used.")
            return

        used_numbers.add(number)
        available_numbers.remove(number)
        number_entry.delete(0, tk.END)
        
        if mark_number(user_card, number):
            display_bingo_card(user_frame, user_card)
            messagebox.showinfo("Info", f"Number {number} marked on your card!")
        else:
            messagebox.showwarning("Warning", f"Number {number} not found on your Bingo card.")
        
        mark_number(computer_card, number)
        display_bingo_card(computer_frame, computer_card)
        
        if check_bingo(user_card):
            display_bingo_card(user_frame, user_card)
            end_game("BINGOOOO! You won!")
            return
        elif check_bingo(computer_card):
            display_bingo_card(computer_frame, computer_card)
            end_game("BINGOOOO! Computer won!")
            return
        
        computer_turn()

    def computer_turn():
        if game_over:
            return

        if not available_numbers:
            messagebox.showinfo("Game Over", "No more numbers are available.")
            root.destroy()
            return

        computer_number = random.choice(available_numbers)
        available_numbers.remove(computer_number)
        used_numbers.add(computer_number)
        
        messagebox.showinfo("Computer Turn", f"Computer chose number: {computer_number}")
        
        mark_number(user_card, computer_number)
        mark_number(computer_card, computer_number)
        
        display_bingo_card(user_frame, user_card)
        display_bingo_card(computer_frame, computer_card)
        
        if check_bingo(user_card):
            display_bingo_card(user_frame, user_card)
            end_game("BINGOOOO! You won!")
            return
        elif check_bingo(computer_card):
            display_bingo_card(computer_frame, computer_card)
            end_game("BINGOOOO! Computer won!")
            return
        
    user_card = generate_bingo_card()
    computer_card = generate_bingo_card()
    used_numbers = set()
    available_numbers = list(range(1, 76))

    root = tk.Tk()
    root.title("Bingo Game")

    user_frame = tk.Frame(root)
    user_frame.pack(side=tk.LEFT, padx=20, pady=20)
    computer_frame = tk.Frame(root)
    computer_frame.pack(side=tk.RIGHT, padx=20, pady=20)

    display_bingo_card(user_frame, user_card)
    display_bingo_card(computer_frame, computer_card)

    number_entry = tk.Entry(root, font=("Arial", 14))
    number_entry.pack(pady=10)

    submit_button = tk.Button(root, text="Submit Number", font=("Arial", 14), command=user_turn)
    submit_button.pack(pady=10)

    root.mainloop()

# Welcome the user
print("WELCOME TO BINGO!")
playername = input("Enter your name: ")                  
print(f"Hi, {playername.upper()}!")
play_or_not = input("Enter 'start' to play against the computer: ")
if play_or_not.lower() == "start":
    print("Let's start the game!")
    game_flow_user_vs_computer()
else:
    print("Maybe next time! Goodbye!")
