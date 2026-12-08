import random

questions = [
    ("Which keyword creates a function?", ["func", "def", "make", "lambda"], "def"),
    ("What does len('hello') return?", ["4", "5", "6", "Error"], "5"),
    ("Which of these cannot be changed?", ["list", "dict", "tuple", "set"], "tuple"),
    ("What is 7 // 2?", ["3.5", "4", "3", "1"], "3"),
    ("Which one starts a loop?", ["for", "if", "def", "try"], "for"),
]


def ask(question, options, answer):
    print(f"\n{question}")
    shuffled = random.sample(options, len(options))

    for letter, option in zip("abcd", shuffled):
        print(f"  {letter}) {option}")

    reply = ""
    while reply not in ("a", "b", "c", "d"):
        reply = input("Your answer: ").strip().lower()

    picked = shuffled["abcd".index(reply)]

    if picked == answer:
        print("Correct!")
        return True

    print(f"Not quite. It was {answer}.")
    return False


score = 0
for question, options, answer in random.sample(questions, len(questions)):
    if ask(question, options, answer):
        score += 1

print(f"\nYou scored {score} out of {len(questions)}.")
