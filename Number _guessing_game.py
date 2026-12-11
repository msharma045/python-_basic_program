
import random

print("===== NUMBER GUESSING GAME =====")

number = random.randint(1, 100)

attempts = 0

while True:
    guess = int(input("Guess a number (1-100): "))
    attempts = attempts + 1

    if guess == number:
        print("Congratulations! You guessed the correct number.")
        print("Total attempts:", attempts)
        break

    elif guess < number:
        print("Too low! Try again.")

    else:
        print("Too high! Try again.")
