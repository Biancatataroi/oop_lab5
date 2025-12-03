#---
from coffee import *
from barista import Barista

def choose_coffee():
    print("\nWhat coffee do you want?")
    print("1. Cappuccino")
    print("2. Pumpkin Spice Latte")
    print("3. Americano")
    print("4. Syrup Cappuccino")

    choice = input("Choose 1-4: ")

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice! Try again.")
        return choose_coffee()

    print("\nChoose intensity:")
    print("1. Light")
    print("2. Normal")
    print("3. Strong")
    intensity_choice = input("Choose 1-3: ")

    intensities = {
        "1": Intensity.LIGHT,
        "2": Intensity.NORMAL,
        "3": Intensity.STRONG
    }

    intensity = intensities.get(intensity_choice, Intensity.NORMAL)

    if choice == "1":
        milk = int(input("Milk (ml): "))
        return Cappuccino(intensity, milk)

    elif choice == "2":
        milk = int(input("Milk (ml): "))
        pumpkin = int(input("Pumpkin spice (mg): "))
        return PumpkinSpiceLatte(intensity, milk, pumpkin)

    elif choice == "3":
        water = int(input("Water (ml): "))
        return Americano(intensity, water)

    elif choice == "4":
        milk = int(input("Milk (ml): "))

        print("\nChoose syrup:")
        print("1. Macadamia")
        print("2. Vanilla")
        print("3. Coconut")
        print("4. Caramel")
        print("5. Chocolate")
        print("6. Popcorn")

        syrup_choice = input("Choose 1-6: ")

        syrups = {
            "1": SyrupType.MACADAMIA,
            "2": SyrupType.VANILLA,
            "3": SyrupType.COCONUT,
            "4": SyrupType.CARAMEL,
            "5": SyrupType.CHOCOLATE,
            "6": SyrupType.POPCORN
        }

        syrup = syrups.get(syrup_choice, SyrupType.VANILLA)
        return SyrupCappuccino(intensity, milk, syrup)


def main():
    barista = Barista()

    while True:
        coffee = choose_coffee()
        barista.makeCoffee(coffee)

        again = input("\nDo you want another coffee? (yes/no): ").lower()
        if again != "yes":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
