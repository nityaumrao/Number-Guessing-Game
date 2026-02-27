import random
print ("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
print("Please select the difficulty level:")
print("1. Easy (10 chances)")
print("2. Medium (5 chances)")
print("3. Hard (3 chances)")
if(input() == "1"):
    chances = 10
    print("You have 10 chances to guess the number.")
elif(input() == "2"):
    chances = 5
    print("You have 5 chances to guess the number.")
elif(input() == "3"):
    chances = 3
    print("You have 3 chances to guess the number.")
else:
    print("Invalid input")
    exit()
num = random.randint(1, 100)
count = 0
while chances > 0:
    guess = int(input("Enter your guess: "))
    if(guess == num):
        print(f"Congratulations! You guessed the number in {count} attempts.")
        break
    elif(guess < num):
        print("Too low!")
    else:
        print("Too high!")
    chances -= 1
    count += 1
if(chances == 0):
    print("You lost! The number was", num)

