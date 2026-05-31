import random

random_number = random.randint(1, 20)
guess_number = input("guess a number between 1 and 20: ")
guess_number = int(guess_number)
while guess_number != random_number:
    if random_number > guess_number:
        print("your guess is less than the rando, number")
    else:        
        print("your guess is greater than the random number")
    guess_number = input("guess a number between 1 and 20: ")
    guess_number = int(guess_number)
print("Congratulations! You guessed the number.")