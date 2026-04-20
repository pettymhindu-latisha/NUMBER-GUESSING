import random
import sys

DIFFICULTIES = {
    "1": ("Easy", 1, 50, 8),
    "2": ("Medium", 1, 100, 10),
    "3": ("Hard", 1, 200, 12),
}

def hot_cold_hint(guess: int, secret: int, last_distance: float | None) -> tuple[str, float]:
    dist = abs(guess - secret)
    if dist == 0:
        return "You got it!", 0.0

    if dist <= 5:
        hint = "Burning hot"
    elif dist <= 15:
        hint = "Warm"
    elif dist <= 40:
        hint = "Cool"
    else:
        hint = "Cold"

    if last_distance is None:
        trend = ""
    elif dist < last_distance:
        trend = " Getting warmer."
    elif dist > last_distance:
        trend = " Getting colder."
    else:
        trend = " Same distance - try a different number."

    return f"{hint}.{trend}", float(dist)


def play_round(name: str, low: int, high: int, max_attempts: int) -> bool:
    secret = random.randint(low, high)
    last_distance: float | None = None
    guess_left = max_attempts
    attempt_num = 0

    print(f"I'm thinking of a number between {low} and {high}. You have {max_attempts} attempts.")

    while guess_left > 0:
        attempt_num += 1
        raw = input(f"Guess #{attempt_num} ({guess_left} left): ").strip()

        try:
            guess = int(raw)
        except ValueError:
            attempt_num -= 1
            print("Please enter a valid number.")
            continue

        if guess == secret:
            print(f"Great job, {name}! You guessed the number in {attempt_num} attempts.")
            return True

        guess_left -= 1
        hint, last_distance = hot_cold_hint(guess, secret, last_distance)
        print(hint)

        if guess_left == 0:
            print(f"Sorry, {name}. You've run out of attempts. The number was {secret}.")
            return False


def choose_difficulty() -> tuple[str, int, int, int]:
    print("Choose a difficulty level:")
    print("1: Easy")
    print("2: Medium")
    print("3: Hard")
    choice = input("Enter your choice (1-3): ").strip()

    if choice not in DIFFICULTIES:
        print("Invalid choice. Defaulting to Easy.")
        choice = "1"

    return DIFFICULTIES[choice]


def main():
    print("Welcome to the number guessing game!")
    name = input("What is the name of the player? ").strip()
    label, low, high, max_attempts = choose_difficulty()
    print(f"Hello, {name}! Let's start the game at {label} difficulty.")

    while True:
        if play_round(name, low, high, max_attempts):
            print("Congratulations! You win!")
        else:
            print("Better luck next time!")

        play_again = input("Do you want to play again? (y/n): ").strip().lower()
        if play_again != "y":
            print("Thanks for playing, goodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)