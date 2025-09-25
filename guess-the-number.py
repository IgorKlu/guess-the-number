import random

number = random.randint(1, 10)
attempts = 0

while True:

    try:
        guess = int(input("Guess the number from 1-10: "))
    except ValueError:
        print("Type in a number!")
        continue

    attempts += 1

    if guess < number:
        print("too low")
    elif guess > number:
        print("too high")
    else:
        print(f"You guessed in {attempts} attempts")
        break




