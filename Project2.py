import random

def play_game():
    choices = ["rock", "paper", "scissors"]
    computer = random.choice(choices)
    user = input("Enter rock, paper, or scissors: ").lower()

    if user not in choices:
        print("Invalid choice!")
        return

    print(f"Computer chose: {computer}")

    if user == computer:
        print("It's a tie!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("You win!")
    else:
        print("You lose!")

play_game()