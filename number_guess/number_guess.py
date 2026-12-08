import random


def play():
    secret = random.randint(1, 100)
    tries = 0

    print("I picked a number between 1 and 100. Can you find it?")

    while True:
        answer = input("Your guess: ").strip()

        if not answer.isdigit():
            print("Numbers only, please.")
            continue

        guess = int(answer)
        tries += 1

        if guess < secret:
            print("Too low.")
        elif guess > secret:
            print("Too high.")
        else:
            print(f"You got it in {tries} tries!")
            break


while True:
    play()
    if input("Play again? (y/n): ").strip().lower() != "y":
        print("Bye!")
        break
