#Assignment: Programming Project #2
#Name: Hugo Pires Almeida

class Beverage:
    def __init__(self, name, price):
        self.name = name      #drink name
        self.price = price    #drink price

class VendingMachine:
    def __init__(self):
        #list of drink objects
        self.drinks = [
            Beverage("Coke", 1.50),
            Beverage("Pepsi", 1.25),
            Beverage("Sprite", 1.00),
            Beverage("Water", 0.75),
            Beverage("Gatorade", 2.00),
            Beverage("Tea", 1.75)
        ]

    def run(self):
        while True:      #to make the vending machine never stop
            print("\nVending Machine")

            #show menu
            for i, d in enumerate(self.drinks):
                print(f"{i+1}. {d.name} - ${d.price}")

            #get user choice
            choice = int(input("Choose a drink (1-6): "))
            drink = self.drinks[choice - 1]

            print(f"You chose {drink.name}. Cost: ${drink.price}")

            #get money
            money = float(input("Insert money: "))

            #check if theres enough money
            if money >= drink.price:
                print(f"Vending {drink.name}...")
                if money > drink.price:
                    print(f"Change returned: ${money - drink.price}")
            else:
                print("Not enough money. Try again.")

#run the machine
machine = VendingMachine()
machine.run()
