# main.py

import data
import sandwich_maker
import cashier

# Create variables from data dictionaries
resources = data.resources
recipes = data.recipes

# Create instances
sandwich_machine = sandwich_maker.SandwichMaker(resources)
cash_register = cashier.Cashier()

is_on = True

while is_on:
    choice = input("What would you like? (small/medium/large/report/off): ").lower()

    if choice == "off":
        is_on = False

    elif choice == "report":
        print("Resources:")
        for item in resources:
            print(f"{item}: {resources[item]}")
        print(f"Money: ${cash_register.money_collected}")

    elif choice in recipes:
        order = recipes[choice]
        if sandwich_machine.check_resources(order["ingredients"]):
            payment = cash_register.process_coins()
            if cash_register.transaction_result(payment, order["cost"]):
                sandwich_machine.make_sandwich(choice, order["ingredients"])

    else:
        print("Invalid option. Please choose small, medium, or large.")
