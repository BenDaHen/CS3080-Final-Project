#CS3080 FA25
#Ben Wilmer
#Dice Rolling Simulator - Final Project

#Imports
import random
import time
import sys

#Dice Class
class Dice:
    def __init__(self, m):
        self.sides = m

    #Function to roll a single die
    def rollDice(self):
        #Generate random number for a die
        dieNumber = str(random.randrange(1, self.sides)) #start, stop, step

        #Return the randomly generated number
        return dieNumber

#Function for animated text output
def animatedPrint(text):
    for character in text:
        sys.stdout.write(character)
        sys.stdout.flush()
        time.sleep(0.02)
    print("") #Newline

def main():
    print("""\n===========================================\n
          DICE ROLLING SIMULATOR
          \n===========================================\n""")
    
    #Get user input for n dice with m sides
    n = input("Enter the number of dice to be rolled:\n")
    m = input("\nEnter the number of sides for each die:\n")

    #Convert to integers
    n = int(n)
    m = int(m)

    #Terminal output
    print("\nYou have selected: " + str(n) + " dice with " + str(m) + " sides each.\n")
    animatedPrint("Rolling dice...")
    time.sleep(3)
    print("===========================================\nDice Results:\n")

    #Roll the dice
    for i in range(n):
        newDie = Dice(m)
        rolledNumber = newDie.rollDice()
        animatedPrint("Roll for die #" + str(i+1) + ": " + str(rolledNumber))
    print("===========================================")

#Start in Main
if __name__ == "__main__":
    main()