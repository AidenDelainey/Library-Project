########
# Dice #
########


########## Import ##########
import random

########## List ###########
dice_value = [4, 6, 8, 10, 12, 20]

########## Varibles ##########
amount_dice = 6

########### function ##########
def dice_check():
    print("Dice imported")

def dice_roll(value, dice_value):
    die = dice_value[value]
    print(f"rolled a d{die} and rolled a", random.randint(1,die))
    
if __name__ == '__main__':
    print("Dice is alone")