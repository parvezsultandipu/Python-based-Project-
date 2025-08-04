import random

num = random.randint(1, 100)
attempts = 0

print("Guess a number between 1 and 100")

while True:
    guess = int(input("Your guess: "))
    attempts += 1

    if guess < num:
        print("Too low!")
    elif guess > num:
        print("Too high!")
    else:
        print(f"Correct! It took you {attempts} tries.")
        break

