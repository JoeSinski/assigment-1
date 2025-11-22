class Cashier:
    def __init__(self):
        pass

    def process_coins(self):
        """Process coin input from the user"""
        print("Insert payment:")
        dollars = int(input("how many dollars?: "))
        halves = int(input("how many half dollars?: "))
        quarters = int(input("how many quarters?: "))
        nickels = int(input("how many nickels?: "))
        total = 1.0*dollars + 0.5*halves + 0.25*quarters + 0.05*nickels
        return total

    def transaction_result(self, coins, cost):
        """Check if transaction is successful"""
        if coins < cost:
            print("Sorry that's not enough money. Money refunded.")
            return False
        elif coins > cost:
            print(f"Here is ${round(coins-cost, 2)} in change.")
            return True
        else:
            print("Perfect change! No change returned.")
            return True
