import random
print ("Welcome to the Rock, Paper, Scissors game!")
game_logo="""

██████████████████████████
█▄─▄▄▀█─▄▄─█─▄▄▄─█▄─█─▄███
██─▄─▄█─██─█─███▀██─▄▀████
▀▄▄▀▄▄▀▄▄▄▄▀▄▄▄▄▄▀▄▄▀▄▄▀▀▀
█████████████████████████████████
█▄─▄▄─██▀▄─██▄─▄▄─█▄─▄▄─█▄─▄▄▀███
██─▄▄▄██─▀─███─▄▄▄██─▄█▀██─▄─▄███
▀▄▄▄▀▀▀▄▄▀▄▄▀▄▄▄▀▀▀▄▄▄▄▄▀▄▄▀▄▄▀▀▀
██████████████████████████████████████████████
█─▄▄▄▄█─▄▄▄─█▄─▄█─▄▄▄▄█─▄▄▄▄█─▄▄─█▄─▄▄▀█─▄▄▄▄█
█▄▄▄▄─█─███▀██─██▄▄▄▄─█▄▄▄▄─█─██─██─▄─▄█▄▄▄▄─█
▀▄▄▄▄▄▀▄▄▄▄▄▀▄▄▄▀▄▄▄▄▄▀▄▄▄▄▄▀▄▄▄▄▀▄▄▀▄▄▀▄▄▄▄▄▀
"""
print (game_logo)
won_logo = """
( _\    /_ )
 \ _\  /_ / 
  \ _\/_ /_ _
  |_____/_/ /|
  (  (_)__)J-)
  (  /`.,   /
   \/  ;   /
    | === |
"""
paper = """
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)

 """
scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

"""
rock = """     
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)

 """
print ("let's play the game!")

user_choice = input("Enter your choice: rock, paper, or scissors: ")
game_options= ["rock", "paper", "scissors"]
computer_choice = random.choice(game_options)

if computer_choice == "rock":
    print("Computer chose Rock")
    print(rock)
if computer_choice == "paper":
    print("Computer chose Paper")
    print(paper)
else:
    print("Computer chose Scissors")
    print(scissors)

if user_choice == "rock":
    print("user choosed the Rock")
    print(rock)
    user_choice_pattern = rock
    if computer_choice == "scissors":
        print("You win!")
        print(won_logo)
    elif computer_choice == "paper":
        print("You lose!")
    elif computer_choice == "rock":
        print("It's a tie!")
    
elif user_choice == "paper":
    print("user choosed the Paper")
    print(paper)
    user_choice_pattern = paper
    if computer_choice == "rock":
        print("You win!")
        print(won_logo)
    elif computer_choice == "scissors":
        print("You lose!")
    elif computer_choice == "paper":
        print("It's a tie!")
elif user_choice == "scissors":
    print("user choosed the Scissors")
    print(scissors)
    user_choice_pattern = scissors
    if computer_choice == "paper":
        print("You win!")
        print(won_logo)
    elif computer_choice == "rock":
        print("You lose!")
    elif computer_choice == "scissors":
        print("It's a tie!")

else:
    print("Invalid input. Please choose rock, paper, or scissors.")
    exit()  



