import random

secret_number = random.randint(1, 50)

while True:
    try:
        guess=int(input("guess the number between 1 and 50"))

        if guess <  secret_number:
           print("too low!, try again")
        elif guess > secret_number:
          print("too high!, try again")
        else:
           print(" congrats ur guess is correct")
           break

    except ValueError:
        print("please enter the valid number.")