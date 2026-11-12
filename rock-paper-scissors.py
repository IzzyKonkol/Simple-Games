import random

possible_actions = ["rock", "paper", "scissors"]

while True:
    choice = input("Select rock, paper, or scissors: ").strip().lower()
    if choice not in possible_actions:
        print("Invalid choice. Please select rock, paper, or scissors.")
        continue

    computer_action = random.choice(possible_actions)
    print(f"\nYou chose {choice}, computer chose {computer_action}\n")

    if computer_action == choice:
        print("It's a tie.")
    elif (
        (choice == "rock" and computer_action == "scissors")
        or (choice == "paper" and computer_action == "rock")
        or (choice == "scissors" and computer_action == "paper")
    ):
        print("You win!")
    else:
        print("You lose.")

    play_again = input("Play again? (y/n): ")
    if play_again.strip().lower() != "y":
        break
