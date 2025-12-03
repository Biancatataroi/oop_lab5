from coffee import *

class Barista:

    def makeCoffee(self, coffee):
        print("\nPreparing order...")
        coffee.printCoffeeDetails()

        if isinstance(coffee, Cappuccino):
            coffee.makeCappuccino()

        elif isinstance(coffee, PumpkinSpiceLatte):
            coffee.makePumpkinSpiceLatte()

        elif isinstance(coffee, Americano):
            coffee.makeAmericano()

        elif isinstance(coffee, SyrupCappuccino):
            coffee.makeSyrupCappuccino()

        else:
            print("Unknown coffee type.")

        print("Order completed.\n")
