import random
def guessing_game():
    secret_number = random.randint(1,100)
    attempts = 0
    print("---number Guessing game---")
    print("I have selected a random number between 1 and 100. Try to guess it!")
    while True:
        try:
            guess = int(input("Enter your guess:"))
            attempts +=1
            if guess<secret_number:
                print("Too low! Try again.")
            elif guess>secret_number:
                print("Too high! Try again.")
            else:
                print(
                    f"Congratulations! You guessed the correct number in {attempts}" "attempt."
                )
                break
        except ValueError:
            print("please enter a valid integer.")
guessing_game()
