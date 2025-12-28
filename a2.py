import random
play=True
number=str(random.randint(10,20))
print("Lets guess a number between 10 and 20")
print("The game will end when you guess the correct number")
while play:
    guess=input("Enter your guess: ")
    if guess==number:
        print("Congratulations! You guessed the correct number:", number)
        print("The number was:", number)
        break
    else:
        print("Wrong guess. Try again!")
