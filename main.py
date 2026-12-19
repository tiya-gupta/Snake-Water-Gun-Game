'''
1 for snake
-1 for water
0 for gun
'''
import random


computer = random.choice([-1, 0, 1])
youDict = {1: "s", -1: "w", 0: "g"}
reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}

you = int(input("Enter your choice: "))

# By now we have 2 numbers (variables), you and computer

print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")

if(computer == you):
    print("Its a draw")

else:
    if(computer ==-1 and you ==1):
        print("You win!")

    elif(computer ==-1 and you ==0):
        print("You lose!")

    elif(computer ==1 and you ==-1):
        print("You lose!")

    elif(computer ==1 and you ==0):
        print("You win!")

    elif(computer ==0 and you ==-1):
        print("You win!")

    elif(computer ==0 and you ==1):
        print("You lose!")


    else:
        print("Something went wrong!")