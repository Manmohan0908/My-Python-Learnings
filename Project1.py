#Random number generator game
import random
value = random.randint(1,100)
#print(value)
while True:
    uservalue = input("Enter your guess no. :")
    if(uservalue == "Q"):
        print("You Quit")
        break
    
    uservalue = int(uservalue)

    if(uservalue == value):
        print("You are right MF || Game Completed")
        break

    elif(uservalue < value):
        print("Your value is smaller than target value...|| Idiot MF")

    else:
        print("Your value is larger than target value...|| Idiot MF") 

print("---Game over---\n""Do something Productive MF")