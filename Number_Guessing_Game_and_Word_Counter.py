
import random
import re

def guessing_game():
    secret = random.randint(1, 100)
    attempts = 0
    print("Guess a number from 1 to 100.")
    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Enter a whole number!")
            continue
        if not 1 <= guess <= 100:
            print("Enter a number from 1 to 100!")
            continue
        attempts += 1
        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print("Correct! Attempts:", attempts)
            print("Score:", max(0, 100 - (attempts - 1) * 10))
            break

def word_count():
    filename = input("Enter text file name: ")
    try:
        with open(filename, "r", encoding="utf-8") as file:
            words = re.findall(r"[a-z]+(?:'[a-z]+)?", file.read().lower())
    except (OSError, UnicodeError):
        print("Unable to read the file!")
        return
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    if not counts:
        print("No words found!")
        return
    print("Most common words:")
    for word, count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:5]:
        print(word, ":", count)

def main():
    while True:
        print("\n1. Guessing Game\n2. Word Count\n3. Quit")
        choice = input("Enter your choice: ")
        if choice == "1":
            guessing_game()
        elif choice == "2":
            word_count()
        elif choice == "3":
            break
        else:
            print("Invalid choice!")
            continue
        input("\nPress Enter to continue...")

main()
