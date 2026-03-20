import random
num = random.randint(1,100)
print("Welcome to the Number Guessing Game!")
print("Computer has chosen a number between 1 - 100, your turn to guess the number")
turns = 0 
while True:
    guess = int(input("Enter the number:"))
    if guess == num :
        print("\n You got the number right!")
        break
    elif guess > num:
        print("Smaller number please!")
    elif guess < num:
        print("Bigger number please!")
    turns+=1
print("Number of turns =", turns+1)



