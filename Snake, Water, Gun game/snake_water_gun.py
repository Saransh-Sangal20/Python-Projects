# Rules: Snake beats Water, 
#        Water beats Gun, 
#        Gun beats Snake

import random
print("-"*45)
print("WELCOME TO PYTHON'S SNAKE, WATER, GUN GAME!")
print("-"*45)
print("Rules are simple:")
print("Snake beats Water")
print("Water beats Gun")
print("Gun beats Snake")
print("-"*45)
print("Let's Play!")
print("-"*45)
pcount = ccount = 0
dict1 = {1:"s", 2:"w", 3:"g"}    # For mapping random values with actual choices
dict2 = {"s":"Snake", "w":"Water", "g":"Gun"}    # For mapping the letters (s/w/g) with actual choices
ans = "y"
while (ans == "y"):
    player = input("Enter your choice (s/w/g): ").lower()
    if (player == "s" or player == "w" or player == "g"):
        computer = random.randint(1,3)
        comp_choice = dict1[computer]
        print("-"*45)
        print("You chose", dict2[player])
        print("Computer chose", dict2[comp_choice])

        if (player == comp_choice):
            print("It's a draw!")
        else:
            if (player == "s" and comp_choice == "w"):
                print("You Win!")
                print("Snake beats Water")
                pcount+=1
            elif (player == "s" and comp_choice == "g"):
                print("Computer Wins!")
                print("Gun beats Snake")
                ccount+=1
            elif (player == "w" and comp_choice == "s"):
                print("Computer Wins")
                print("Snake beats Water")
                ccount+=1
            elif (player == "w" and comp_choice == "g"):
                print("You Win!")
                print("Water beats Gun")
                pcount+=1
            elif (player == "g" and comp_choice == "s"):
                print("You Win!")
                print("Gun beats Snake")
                pcount+=1
            elif (player == "g" and comp_choice == "w"):
                print("Computer Wins!")
                print("Water beats Gun")
                ccount+=1
            else:
                print("Something Went Wrong!")
        print("-"*45)
        ans = input("Play again? (y/n): ")
        print("-"*45)
    else:
        print("Invalid Choice!")
print("Score--> You:", pcount, "Computer:", ccount)
print("-"*45)
# The code implements a simple game of Snake, Water, Gun where the user plays against the computer.