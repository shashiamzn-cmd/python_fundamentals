rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
list1=[rock,paper, scissors]
user_choice=int(input("what do you choose 0 for rock, 1 for paper 2 for scissors\n"))
print(f"You chose: {list1[user_choice]}")

import random
computer_choice = random.randint(0,2)
print(f"You chose: {list1[user_choice]}")
if user_choice==computer_choice:
    print("Draw")
# if user_choice==0 and computer_choice==1:
