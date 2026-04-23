import random

number = random.randint(1, 100)

print("Guess the number between 1 and 100")

while True:
    try:
        guess = int(input("Enter your guess: "))

        if guess < 1 or guess > 100:
            print("Invalid input! Choose between 1 and 100")
            continue

        elif guess < number:
            print("Too low")

        elif guess > number:
            print("Too high")

        else:
            print("Correct! You Won 🎉")
            break

    except ValueError:
        print("Please enter a valid number!")