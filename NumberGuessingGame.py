import random

print("Welcome to the Number Guessing Game.\nYou have 7 chances to guess the number. Good Luck!")

low = int(input("Enter the Lower Bound: "))
high = int(input("Enter the Upper Bound: "))

print(f"\nYou have 7 chances to guess the number between {low} and {high}")

num = random.randint(low, high)

chances = 7
guesscount = 0

while guesscount < chances:
    guesscount += 1
    guess = int(input("Enter your guess: "))

    if guess == num:
        print(f"You guessed correctedly! The number was {num}. You took {guesscount} guesses")
        break
    elif guesscount >= chances and guess != num:
        print(f"Sorry! You didn't guess correctedly.")
    
    elif guess < num:
        print(f"Too low! Try a higher number.")

    elif guess > num:
        print(f"Too high! Try a lower number.")

   