import restaurant_menu
from datetime import datetime

cart = {}


def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))

            if value <= 0:
                print("Please enter a positive number")
            else:
                return value

        except ValueError:
            print("Invalid input! Please enter a number.")


def add_to_cart():
    restaurant_menu.display_menu()

    item_id = get_positive_integer(
        "Enter a food item number: "
    )

    if item_id not in restaurant_menu.food_menu:
        print("Invalid food item number!")
        return

    quantity = get_positive_integer(
        "Enter quantity: "
    )

    if item_id in cart:
        cart[item_id]["quantity"] += quantity
    else:
        item = restaurant_menu.food_menu[item_id]

        cart[item_id] = {
            "name": item["name"],
            "price": item["price"],
            "quantity": quantity
        }

    print("Item added to cart successfully!")


def display_cart():
    if not cart:
        print("\nYour cart is empty!")
        return

    print("\n========== YOUR SHOPPING CART ==========")
    print("{:<15}{:<10}{:<10}{:<10}".format(
        "Food Name", "Price", "Quantity", "Total"
    ))

    grand_total = 0

    for item in cart.values():
        total = item["price"] * item["quantity"]
        grand_total += total

        print("{:<15}{:<10}{:<10}{:<10}".format(
            item["name"],
            item["price"],
            item["quantity"],
            total
        ))

    print("-" * 45)
    print("Grand Total: Rs.", grand_total)


def checkout():
    if not cart:
        print("Your cart is empty!")
        return

    display_cart()

    print("\n========== BILL ==========")
    print("Date and Time:", datetime.now())
    print("Thank you for visiting our restaurant!")
    print("Your order has been placed successfully!")

    cart.clear()


def main():
    while True:
        print("\n====== RESTAURANT FOOD ORDERING SYSTEM ======")
        print("1. Display Food Menu")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            restaurant_menu.display_menu()

        elif choice == "2":
            add_to_cart()

        elif choice == "3":
            display_cart()

        elif choice == "4":
            checkout()

        elif choice == "5":
            print("Thank you! Visit again.")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()