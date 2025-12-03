from enum import Enum


class Intensity(Enum):
    LIGHT = "Light"
    NORMAL = "Normal"
    STRONG = "Strong"

class SyrupType(Enum):
    MACADAMIA = "Macadamia"
    VANILLA = "Vanilla"
    COCONUT = "Coconut"
    CARAMEL = "Caramel"
    CHOCOLATE = "Chocolate"
    POPCORN = "Popcorn"


# base class

class Coffee:
    def __init__(self, intensity: Intensity):
        self.coffeeIntensity = intensity
        self.name = "Coffee"

    def printCoffeeDetails(self):
        print(f"{self.name}")
        print(f"Intensity: {self.coffeeIntensity.value}")



class Cappuccino(Coffee):
    def __init__(self, intensity: Intensity, mlOfMilk: int):
        super().__init__(intensity)
        self.mlOfMilk = mlOfMilk
        self.name = "Cappuccino"

    def printCoffeeDetails(self):
        super().printCoffeeDetails()
        print(f"Milk: {self.mlOfMilk} ml")

    def makeCappuccino(self):
        print(f"\nMaking {self.name}...")
        print("1. Grind beans")
        print("2. Add milk")
        print("3. Pour into cup")
        return self


class PumpkinSpiceLatte(Coffee):
    def __init__(self, intensity: Intensity, milk: int, pumpkin: int):
        super().__init__(intensity)
        self.mlOfMilk = milk
        self.mgOfPumpkinSpice = pumpkin
        self.name = "PumpkinSpiceLatte"

    def printCoffeeDetails(self):
        super().printCoffeeDetails()
        print(f"Milk: {self.mlOfMilk} ml")
        print(f"Pumpkin spice: {self.mgOfPumpkinSpice} mg")

    def makePumpkinSpiceLatte(self):
        print(f"\nMaking {self.name}...")
        print("1. Grind beans")
        print("2. Add milk")
        print("3. Add pumpkin spice")
        print("4. Stir and serve")
        return self


class Americano(Coffee):
    def __init__(self, intensity: Intensity, water: int):
        super().__init__(intensity)
        self.mlOfWater = water
        self.name = "Americano"

    def printCoffeeDetails(self):
        super().printCoffeeDetails()
        print(f"Water: {self.mlOfWater} ml")

    def makeAmericano(self):
        print(f"\nMaking {self.name}...")
        print("1. Grind beans")
        print("2. Add hot water")
        return self


class SyrupCappuccino(Coffee):
    def __init__(self, intensity: Intensity, milk: int, syrup: SyrupType):
        super().__init__(intensity)
        self.mltrOfMilk = milk
        self.syrup = syrup
        self.name = "SyrupCappuccino"

    def printCoffeeDetails(self):
        super().printCoffeeDetails()
        print(f"Milk: {self.mltrOfMilk} ml")
        print(f"Syrup: {self.syrup.value}")

    def makeSyrupCappuccino(self):
        print(f"\nMaking {self.name}...")
        print("1. Grind beans")
        print("2. Add milk")
        print(f"3. Add syrup ({self.syrup.value})")
        return self
