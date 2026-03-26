# --- Base Class ---
class MenuItem:
    def __init__(self, name, base_price):
        self.name = name
        self.base_price = base_price

    def get_price(self):
        return self.base_price

    def __str__(self):
        return f"{self.name} - ${self.get_price():.2f}"


# --- Pizza Base Class ---
class Pizza(MenuItem):
    def __init__(self, name, base_price, size="Medium"):
        super().__init__(name, base_price)
        self.size = size

    def get_price(self):
        size_multiplier = {"Small": 0.8, "Medium": 1.0, "Large": 1.3}
        return self.base_price * size_multiplier.get(self.size, 1.0)

    def __str__(self):
        return f"{self.size} {self.name} Pizza - ${self.get_price():.2f}"


# Pizza Types
class MargheritaPizza(Pizza):
    def __init__(self, size="Medium"):
        super().__init__("Margherita", 8.0, size)


class PepperoniPizza(Pizza):
    def __init__(self, size="Medium"):
        super().__init__("Pepperoni", 10.0, size)


# --- Burger Base Class ---
class Burger(MenuItem):
    def __init__(self, name, base_price, extra_cheese=False):
        super().__init__(name, base_price)
        self.extra_cheese = extra_cheese

    def get_price(self):
        return self.base_price + (1.5 if self.extra_cheese else 0)

    def __str__(self):
        cheese = " + Extra Cheese" if self.extra_cheese else ""
        return f"{self.name} Burger{cheese} - ${self.get_price():.2f}"


# Burger Types
class CheeseBurger(Burger):
    def __init__(self, extra_cheese=False):
        super().__init__("Cheese", 6.0, extra_cheese)


class VeggieBurger(Burger):
    def __init__(self, extra_cheese=False):
        super().__init__("Veggie", 5.0, extra_cheese)


# --- Drinks Base Class ---
class Drink(MenuItem):
    def __init__(self, name, base_price, size="Medium"):
        super().__init__(name, base_price)
        self.size = size

    def get_price(self):
        size_multiplier = {"Small": 0.8, "Medium": 1.0, "Large": 1.4}
        return self.base_price * size_multiplier.get(self.size, 1.0)

    def __str__(self):
        return f"{self.size} {self.name} - ${self.get_price():.2f}"


# Drink Types
class Coke(Drink):
    def __init__(self, size="Medium"):
        super().__init__("Coke", 2.0, size)


class OrangeJuice(Drink):
    def __init__(self, size="Medium"):
        super().__init__("Orange Juice", 2.5, size)


# --- Fast Food Shop ---
class FastFoodShop:
    def __init__(self):
        self.menu = []
        self.order = []

    def add_menu_item(self, item):
        self.menu.append(item)

    def show_menu(self):
        print("\n--- MENU ---")
        for index, item in enumerate(self.menu, 1):
            print(f"{index}. {item}")
        print("0. Finish Order")

    def take_order(self):
        while True:
            try:
                self.show_menu()
                choice = int(input("Enter item number (0 to finish): "))
                if choice == 0:
                    break
                elif 1 <= choice <= len(self.menu):
                    self.order.append(self.menu[choice - 1])
                    print(f"Added to order: {self.menu[choice - 1]}")
                else:
                    print("Invalid choice! Please select from menu.")
            except ValueError:
                print("Please enter a valid number.")

    def show_bill(self):
        print("\n--- BILL ---")
        total = 0
        for item in self.order:
            print(item)
            total += item.get_price()
        print(f"Total: ${total:.2f}")
        print("Thank you for your order!")


# --- Main Program ---
if __name__ == "__main__":
    shop = FastFoodShop()

    # Add items to menu
    shop.add_menu_item(MargheritaPizza("Small"))
    shop.add_menu_item(MargheritaPizza("Large"))
    shop.add_menu_item(PepperoniPizza("Medium"))
    shop.add_menu_item(CheeseBurger(extra_cheese=True))
    shop.add_menu_item(VeggieBurger())
    shop.add_menu_item(Coke("Large"))
    shop.add_menu_item(OrangeJuice("Small"))

    # Take orders from user
    shop.take_order()

    # Show final bill
    shop.show_bill()
