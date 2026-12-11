food_menu = {
    1: {"name": "idli", "price": 30},
    2: {"name": "dosa", "price": 40},
    3: {"name": "vada", "price": 59},
    4: {"name": "veg meals", "price": 100},
    5: {"name": "tea", "price": 20}
}

def display_menu():
    print("================ Restaurant Food Menu ================")
    print("{:<10}{:<25}{:<10}".format("item no", "food name", "price"))
    print("_" * 48)

    for item_id, item in food_menu.items():
        print("{:<10}{:<25} Rs.{:<18}".format(
            item_id, item["name"], item["price"]
        ))

    print("_" * 48)


display_menu()