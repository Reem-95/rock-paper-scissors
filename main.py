import random


rock = '''
    _______
---'   ____)
      (_____)
   🛘   (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
    📃      _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
  ✂️     __________)
      (____)
---.__(___)
'''
print("Welcome to Rock, Paper, Scissors")
print("What are you thinking?")

game = [rock, paper, scissors]

player = int(input("if you think rock type 0,paper type 1, or scissors type 2!\n"))
if player == 0:
    print(game[0])
elif player == 1:
    print(game[1])
else:
    print(game[2])

print("Computer chose:")
computer = random.randint(0, 2)

if computer== 0:
    print(game[0])
elif computer== 1:
    print(game[1])
else:
    print(game[2])

if player == computer:
    print("It's a draw!")
elif player == 0 and computer == 2:
    print("You win!")
elif player == 1 and computer == 0:
    print("You win!")
elif player == 2 and  computer== 1:
    print("You win!")
else:
    print("You lose!")
