import random
def number_guessing_game():
  print("--- Number Guessing Game ---")
  lower_bound = 1
  upper_bound = 100
  secret_number = random.randint(lower_bound, upper_bound)
  attempts = 0
  print(
      f"I have generated a random number between {lower_bound} and"
      f" {upper_bound}. Try to guess it!"
  )
  while True:
    try:
      guess = int(input("Enter your guess: "))
      attempts += 1
      if guess < secret_number:
        print("Too low! Try again.")
      elif guess > secret_number:
        print("Too high! Try again.")
      else:
        print(
            f"Congratulations! You found the correct number ({secret_number})"
            f" in {attempts} attempts."
        )
        break
    except ValueError:
      print("Please enter a valid integer.")
number_guessing_game()