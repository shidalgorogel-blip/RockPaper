#Rock paper scissors game.
from abc import ABC, abstractmethod #abstract method
import random

class Player1(ABC):  #abstract class for player 1
    @abstractmethod
    def __init__(self, name):
        pass

class Player2(ABC):  #abstract class for player 2
    @abstractmethod
    def __init__(self, name):
        pass


class PersonPlayer(Player1):
    def __init__(self, name):
        self.name = name
        self.score = 0

    def get_name(self):
            return self.name
    def get_score(self):
            return self.score
    def increment_score(self):
            self.score += 1

class ComputerPlayer(Player2):
    def __init__(self, name):
        self.name = name
        self.score = 0
    def get_name(self):
            return self.name
    def get_score(self):
            return self.score
    def increment_score(self):
            self.score += 1

print('Welcome to this mini game! We will be playing rock, paper, scissors.')




player1 = PersonPlayer("Player 1")
print(player1.name)
player2 = ComputerPlayer("Player 2")
print(player2.name)

rock= "rock"  #options are laid out here 
paper= "paper"
scissors= "scissors"

user_choice= input("Choose rock, paper, or scissors: " ) #user is picking here
print("You chose: " + user_choice)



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
    