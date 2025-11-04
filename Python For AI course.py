import time
import random
import sys


# --- Age Verification ---
age = int(input("Enter your age: "))
if age < 21:
    print("You can not gamble, go home.")
    exit()
print("You can gamble, good luck!\n")

# -- Starting Balance --
balance = 100
# --- Round Counter ---
round_num = 1


# --- Game Loop ---
while balance > 0:
    print(f"\n────────── Round {round_num} ──────────\n")
    round_num += 1
    print(f"Your balance {balance:.2f}$:\n ")
# --- Round Counter ---



    # --- Player Bet ---
    while True:
        try:
            bet = float(input("Enter your bet amount:$"))
            if bet <= 0:
                print("Bet must be greater than 0.")
            elif bet > balance:
                print("You don't have enough balance.")
            else:
                break
        except ValueError:
            print("Please enter a valid number.")

    # --- Player Guess ---
    guess = float(input("What multiplier do you think it will crash at: "))

    # --- Crash Point ---
    crash_point = round(random.uniform(1, 20), 2)
    print("\nGame starting... 🚀")
    time.sleep(0.5)

    # --- Crash Animation ---
    multiplier = 1
    while multiplier < crash_point:
        print(f"Multiplier: {multiplier:.2f}x", end="\r", flush=True)
        multiplier += 0.05
        time.sleep(0.01)

    # --- Final Crash Print ---
    print(f"\nCrashed at {crash_point}x!")

    # --- Win/Lose Check ---
    if guess > crash_point:
        balance -= bet
        print("You lost. Better luck next time!")
    else:
        winnings = bet * guess
        balance += winnings - bet
        print(f"You guessed correctly! You win ${winnings - bet:.2f}!")










