# sandwich_maker.py

class SandwichMaker:
    def __init__(self, resources):
        self.machine_resources = resources

    def check_resources(self, ingredients):
        """Returns True when order can be made, False if ingredients are insufficient."""
        for item in ingredients:
            if ingredients[item] > self.machine_resources.get(item, 0):
                print(f"Sorry, there is not enough {item}.")
                return False
        return True

    def make_sandwich(self, sandwich_size, order_ingredients):
        """Deducts ingredients from resources and makes sandwich."""
        for item in order_ingredients:
            self.machine_resources[item] -= order_ingredients[item]

        print(f"{sandwich_size.capitalize()} sandwich is ready! 🥪")
