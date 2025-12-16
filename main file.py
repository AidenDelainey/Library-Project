##---------------------##
#) Library tester      (#
#) Aiden Delainey      (#
#) dec 15/2025         (#
##---------------------##


########## Imports ##########
from folder_1 import Dice
from folder_2 import Draw
import time
########## Functions ##########
def main():
    Dice.dice_check()
    print(f"there are {Dice.amount_dice}dice in Dice")
    print(f"list values between 0-5")
    Dice.dice_roll(0, Dice.dice_value)
    Dice.dice_roll(5, Dice.dice_value)
    time.sleep(2)
    print(Draw.check)
    print("shapes", Draw.shapes)
    Draw.draw_thing()

########## Main Code ###########
main()