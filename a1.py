import random
options = ['rock', 'paper', 'scissors']
userchoice = input("Enter your choice(rock, paper, or scissors): ")
computerchoice = random.choice(options)
print("Computer chose:", computerchoice)
print("You chose:", userchoice)
if userchoice == computerchoice:
    print("It's a tie!")
elif userchoice == "rock" and computerchoice == "scissors":
    print("Rock will smash scissors. You win!")
elif userchoice == "paper" and computerchoice == "rock":
    print("Paper will cover rock. You win!")
elif userchoice == "scissors" and computerchoice == "paper":
    print("Scissors will cut paper. You win!")
else:
    print("Computer wins!")