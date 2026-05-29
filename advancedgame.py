

import random
import time

playing = True

print("--- Welcome to the Guessing Game! ---")

while playing:
    secret_number = random.randint(1, 20)
    attempts = 5
    
    print("\nI'm thinking of a number between 1 and 20.")
    
    # Using a for loop to show a quick 'countdown' or 'thinking' effect
    for i in range(3, 0, -1):
        print(f"Starting in {i}...")
        time.sleep(0.5)

    while attempts > 0:
        guess = int(input(f"\n({attempts} attempts left) Enter your guess: "))

        if guess == secret_number:
            print("⭐ You got it! Correct!")
            break
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")
        
        attempts -= 1

    if attempts == 0:
        print(f"Game over! The number was {secret_number}.")

    # Using a Boolean to decide if we keep playing
    again = input("\nPlay again? (y/n): ").lower()
    if again != 'y':
        playing = False
        print("Thanks for playing!")
