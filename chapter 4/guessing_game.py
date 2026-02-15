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

        if guess > secret_number:
            print("Too high. Try again.")
        elif guess < secret_number:
            print("Too low. Try again.")
        else:
            print("Congratulations. You guessed the number!")
            print(f"Total guesses: {guess_count}")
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


# 🎯 Mini Project: Guess My Number — Advanced Edition

def choose_difficulty():
    print("\nChoose difficulty level:")
    print("1. Easy (1–100)")
    print("2. Medium (1–1000)")
    print("3. Hard (1–10,000)")

    while True:
        choice = input("Enter choice (1–3): ")
        if choice == "1":
            return 100, 10
        elif choice == "2":
            return 1000, 15
        elif choice == "3":
            return 10000, 20
        else:
            print("Invalid choice. Try again.")

def get_valid_guess(max_number):
    while True:
        try:
            guess = int(input(f"Enter your guess (1–{max_number}): "))
            if 1 <= guess <= max_number:
                return guess
            else:
                print("Number out of range.")
        except ValueError:
            print("Invalid input. Enter a whole number.")

def play_round(player_name, best_score):
    max_number, max_guesses = choose_difficulty()
    secret_number = random.randint(1, max_number)
    guesses = 0

    print(f"\n{player_name}, guess my number between 1 and {max_number}")
    print(f"You have {max_guesses} guesses.")

    while guesses < max_guesses:
        guess = get_valid_guess(max_number)
        guesses += 1

        if guess < secret_number:
            print("Too low. Try again.")
        elif guess > secret_number:
            print("Too high. Try again.")
        else:
            print(f"🎉 Congratulations {player_name}! You guessed the number in {guesses} guesses.")
            if best_score is None or guesses < best_score:
                best_score = guesses
                print("🏆 New best score!")
            return best_score

        if guesses % 5 == 0:
            if guess < secret_number:
                print("💡 Hint: The number is higher.")
            else:
                print("💡 Hint: The number is lower.")

    print("❌ Game Over! You ran out of guesses.")
    print(f"The correct number was {secret_number}.")
    return best_score

def multiplayer_game():
    while True:
        try:
            players = int(input("\nEnter number of players: "))
            if players > 0:
                break
            else:
                print("Must be at least 1 player.")
        except ValueError:
            print("Invalid input.")

    best_scores = {}

    for i in range(players):
        name = input(f"\nEnter name for Player {i + 1}: ")
        best_scores[name] = None

    while True:
        for player in best_scores:
            best_scores[player] = play_round(player, best_scores[player])

        print("\n📊 Best Scores:")
        for player, score in best_scores.items():
            if score:
                print(f"{player}: {score} guesses")
            else:
                print(f"{player}: No win yet")

        again = input("\nPlay another round? (yes/no): ").lower()
        if again != "yes":
            print("Thanks for playing!")
            break

multiplayer_game()
