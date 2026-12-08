import random

beats = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

your_score = 0
computer_score = 0

print("First to 3 wins. Type quit to stop.")

while your_score < 3 and computer_score < 3:
    you = input("rock, paper or scissors? ").strip().lower()

    if you == "quit":
        break

    if you not in beats:
        print("Check your spelling and try again.")
        continue

    computer = random.choice(list(beats))
    print(f"Computer chose {computer}.")

    if you == computer:
        print("It's a tie.")
    elif beats[you] == computer:
        your_score += 1
        print("You win this round.")
    else:
        computer_score += 1
        print("Computer wins this round.")

    print(f"Score: you {your_score}, computer {computer_score}")

print("Game over.")
