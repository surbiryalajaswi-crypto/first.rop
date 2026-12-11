import Resturant_menu
from datetime import datetime

cart={}
def get_positive_integer(message):
    while True:
        try:
            value=int(input(message))
            if value <=0:
                print("please enter positive")
            else:
                return value
        except valueError:
            print("invalid input")

def add_to_cart():
    show_food_menu()
    item_id=get_positive_integer("enter a food item number")