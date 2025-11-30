import random

def game(low, high):
    numb = random.randint(low, high)
    user_numb = numb-1

    while user_numb != numb:
        user_numb = int(input("Enter your guess: "))

        if user_numb > numb:
            print(f"{user_numb} too high")
        elif (user_numb < numb):
            print(f"{user_numb} too low")

    print(f"Your number {user_numb} is correct!\nYou win!!!!")

print("Weclome to the guess number game!\nPlease type lower and higher bound for game")

try:
    min = int(input("Lower bound: "))
    max = int(input("Higher bound: "))
except:
    print("Please type the number")
else:
    game(min,max)