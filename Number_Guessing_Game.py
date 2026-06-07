print("Welcome to the Number Guessing Game!")
import random

from sympy import true
number = random.randint(1, 50)
guess=0;
print("I have selected a number between 1 and 50. Can you guess it?")

while True :
    guess += 1
    try:
        tri=int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if tri>number:
       print(str(tri) + " is too high. Try again.")
       
    elif tri<number:
       print(str(tri) + " is too low. Try again.")
    else:
       print("Congratulations! You guessed the number in the " + str(guess) + " tries!")
       break
     

print("The correct number was: " + str(number))