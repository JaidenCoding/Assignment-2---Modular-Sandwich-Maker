# cashier.py

class Cashier:
    def __init__(self):
        self.money_collected = 0

    def process_coins(self):
        """Returns the total calculated from coins inserted."""
        print("Please insert coins.")
        quarters = int(input("How many quarters?: "))
        dimes = int(input("How many dimes?: "))
        nickels = int(input("How many nickels?: "))
        pennies = int(input("How many pennies?: "))

        total = (quarters * 0.25) + (dimes * 0.10) + \
                (nickels * 0.05) + (pennies * 0.01)

        return total

    def transaction_result(self, coins, cost):
        """Return True when payment is accepted, False if insufficient."""
        if coins >= cost:
            change = round(coins - cost, 2)
            print(f"Here is ${change} in change.")
            self.money_collected += cost
            return True
        else:
            print("Sorry, that's not enough money. Money refunded.")
            return False
