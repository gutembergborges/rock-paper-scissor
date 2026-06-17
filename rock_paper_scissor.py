'''
Create a Rock Paper Scissor game where the player inputs their choice and plays against a computer that 
randomly selects its move, with the game showing who won each round. Add a score counter that tracks player 
and computer wins, and allow the game to continue until the player types 'quit'.
'''

import random

def get_computer_choice():
    choices = ['rock', 'paper', 'scissor']
    return random.choice(choices)

def determine_winner(player_choice, computer_choice):
    if player_choice == computer_choice:
        return 'tie'
    elif (player_choice == 'rock' and computer_choice == 'scissor') or \
         (player_choice == 'paper' and computer_choice == 'rock') or \
         (player_choice == 'scissor' and computer_choice == 'paper'):
        return 'player'
    else:
        return 'computer'

def main():
    player_score = 0
    computer_score = 0

    while True:
        player_choice = input("Enter your choice (r/rock, p/paper, s/scissor) or 'quit' to exit: ").lower()
        
        if player_choice == 'quit' or player_choice == 'q':
            print("Thanks for playing!")
            break
        
        # Map shorthand to full choices
        choice_map = {'r': 'rock', 'p': 'paper', 's': 'scissor'}
        if player_choice in choice_map:
            player_choice = choice_map[player_choice]
        
        if player_choice not in ['rock', 'paper', 'scissor']:
            print("Invalid choice. Please try again.")
            continue
        
        computer_choice = get_computer_choice()
        print(f"Computer chose: {computer_choice}")
        
        winner = determine_winner(player_choice, computer_choice)
        
        if winner == 'player':
            print("You win this round!")
            player_score += 1
        elif winner == 'computer':
            print("Computer wins this round!")
            computer_score += 1
        else:
            print("It's a tie!")
        
        print(f"Score - You: {player_score}, Computer: {computer_score}\n")

if __name__ == "__main__":
    main()