import random

dice_drawing = {
    1: ("_______",
        "|     |",
        "|  o  |",
        "|     |",
        "-------"),

    2: ("_______",
        "|o    |",
        "|     |",
        "|    o|",
        "-------"),

    3: ("_______",
        "|    o|",
        "|  o  |",
        "|o    |",
        "-------"),

    4: ("_______",
        "|o   o|",
        "|     |",
        "|o   o|",
        "-------"),

    5: ("_______",
        "|o   o|",
        "|  o  |",
        "|o   o|",
        "-------"),

    6: ("_______",
        "|o   o|",
        "|o   o|",
        "|o   o|",
        "-------")
    }


roll = input("Roll the dice?(Yes/No): ")


def roll_dice():
    while True:

        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        print("dice rolled : {} and {}".format(dice1, dice2))
        print("\n".join(dice_drawing[dice1]))
        print()
        print("\n".join(dice_drawing[dice2]))
        roll = input("Roll the dice again?  (Yes/No): ")

        if roll.lower() == "no":
            print("opp 🤦‍♀️🤦‍ Bye")
            break

roll_dice()