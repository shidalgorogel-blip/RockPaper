#Rock paper scissors game.

print('Welcome to this mini game! We will be playing rock, paper, scissors.')

rock= "rock"  #options are laid out here 
paper= "paper"
scissors= "scissors"
user_choice= input("Choose rock, paper, or scissors: " ) #user is picking here
print("You chose: " + user_choice)
import random
computer_choice= random.choice([rock, paper, scissors])   #this is the computer picking 
print("It's time for the computer to choose!  " + computer_choice) #After this line it will show what the computer chooses and if it will be a tie, loss or win
if user_choice == computer_choice:
    print("tie!")
if user_choice == rock and computer_choice == scissors:
    print("You win!")
if user_choice == paper and computer_choice == scissors:
    print("Computer wins!")
if user_choice == rock and computer_choice == paper:
    print("Computer wins!")
if user_choice == scissors and computer_choice == paper:
    print("You win!")
if user_choice == scissors and computer_choice == rock:
    print("Computer wins!")
if user_choice == paper and computer_choice == rock:
    print("You win!")
    