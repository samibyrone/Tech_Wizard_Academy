import random

def guess_my_number():
    secret_number = random.randint(1, 1000)
    guess_count = 0

    print("\nGuess my number between 1 and 1000 with the fewest guesses:")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if guess < 1 or guess > 1000:
            print("Number must be between 1 and 1000.")
            continue

        guess_count += 1

        if guess < secret_number:
            print("Too low. Try again.")
        elif guess > secret_number:
            print("Too high. Try again.")
        else:
            print("\n🎉 Congratulations. You guessed the number!")
            print(f"Total guesses: {guess_count}")

            if guess_count <= 10:
                print("Either you know the secret or you got lucky!")
            else:
                print("You should be able to do better!")

            break

def main():
    while True:
        guess_my_number()

        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing!")
            break

main()

print()
print()
print()


# 🎯 Guess-the-Number — Learning Edition

def guess_my_number(teaching_mode=True):
    secret_number = random.randint(1, 1000)
    low = 1
    high = 1000
    guesses = 0

    print("\nGuess my number between 1 and 1000 with the fewest guesses!")

    if teaching_mode:
        print("💡 Teaching Mode ON: Try halving the range each time.\n")

    while True:
        try:
            guess = int(input(f"Enter your guess ({low}–{high}): "))
        except ValueError:
            print("Invalid input. Enter a whole number.")
            continue

        if guess < low or guess > high:
            print("⚠️ Guess is outside the valid range.")
            continue

        guesses += 1

        if guess < secret_number:
            print("Too low. Try again.")
            low = guess + 1
        elif guess > secret_number:
            print("Too high. Try again.")
            high = guess - 1
        else:
            print("\n🎉 Congratulations! You guessed the number.")
            print(f"Total guesses: {guesses}")

            if guesses <= 10:
                print("Either you know the secret or you got lucky!")
            else:
                print("You should be able to do better!")

            break

        if teaching_mode:
            optimal_guess = (low + high) // 2
            print(f"📉 Remaining range: {low}–{high}")
            print(f"💡 Optimal next guess would be around: {optimal_guess}")

        if guesses % 5 == 0:
            print("🔎 Hint: Try guessing the middle of the remaining range!")


def main():
    while True:
        mode = input("\nEnable teaching mode? (yes/no): ").lower()
        teaching_mode = mode == "yes"

        guess_my_number(teaching_mode)

        again = input("\nPlay again? (yes/no): ").lower()
        if again != "yes":
            print("Thanks for playing and learning!")
            break

main()
