import random as rn
import os
import time as tm
from itertools import cycle



dice={1:"⚀",2:"⚁",3:"⚂",4:"⚃",5:"⚄",6:"⚅"}

colors = cycle(["\033[91m", "\033[92m", "\033[93m", "\033[94m", "\033[95m", "\033[96m"])
    
def roll_dice(sides=6):
    """Simulate rolling a dice with a given number of sides."""
    
    for i in range(10):
        os.system('cls' if os.name == 'nt' else 'clear')
        tm.sleep(0.1)
        roll = rn.randint(1, sides)
        color = next(colors)
        
      
        print("Rolling... ",color+dice[roll]+ "\033[0m")
        
    return f"You rolled a {color}{roll} {dice[roll]}\033[0m 🎉"
    
    
print(roll_dice())