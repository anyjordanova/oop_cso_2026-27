from collections import OrderedDict
from random import choice
from typing import Sized

from orders import Pizza

order = {}

def validate_nickname(order_dict, nickname):
    if nickname in order_dict:
        return True
    
    return False

def main():
    print("WELCOME TO PIZZA SHOP")
    username = input("Enter your username: ")
    
    print(f"Welcome {username}.")
    
    while True:
        choice = input("Would you like to order pizza? Type 'y' to proceed or 'n' to exit.")

        match choice.lower():
            case "y" | "yes":
                # Select nickname for pizza
                while True:
                    nickname = input("Enter nickname for your pizza: ")
                    if not validate_nickname(order,nickname):
                        break
                    else:
                        print(f"Nickname {nickname} already exists. Try another one.")
            
                # Get valid pizza sizes
                while True:
                    size = input(f"Please select a pizza size from the following options: {Pizza.get_sizes()}: ")
                    if Pizza.validate_size(size):
                        break
                    else:
                        print(f"Invalid size. Please choose from {Pizza.get_sizes()}.")
                
                # Get toppings
            
                    
                return 
            case "n" | "no":
                print("Thank you for visiting Pizza Shop. Goodbye!")
                break
            case _:
                continue
    
main()