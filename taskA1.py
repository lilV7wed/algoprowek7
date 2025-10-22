# Task 2 - Inheritance and Method Overriding

# Parent class
class Appliance:
    def turn_on(self):
        print("The appliance is now ON.")


# Child class 1
class WashingMachine(Appliance):
    def turn_on(self):
        print("The washing machine starts spinning the clothes.")


# Child class 2
class Microwave(Appliance):
    def turn_on(self):
        print("The microwave starts heating the food.")


# Child class 3
class Refrigerator(Appliance):
    def turn_on(self):
        print("The refrigerator starts cooling the items inside.")


# Demonstration (Polymorphism)
if __name__ == "__main__":
    appliances = [WashingMachine(), Microwave(), Refrigerator()]

    for item in appliances:
        item.turn_on()