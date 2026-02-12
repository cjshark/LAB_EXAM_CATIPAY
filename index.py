class Bank:
    def __init__(self, name, account_number):
        self.name = name
        self.account_number = account_number
        self.balance = 1000

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("\nInsufficient funds!")
        else:
            self.balance -= amount

    def check_balance(self):
        print(f"\nYour Balance is {self.balance}")

    def withdraw_with_fee(self, amount):
        fee = 18
        total = amount + fee
        if total > self.balance:
            print("\nInsufficient funds including fee!")
        else:
            self.balance -= total


def main():
    name = input("\nPlease Enter Name holder: ")
    acc_number = input("\nPlease Enter account number: ")

    account = Bank(name, acc_number)

    while True:
        print("\n----WELCOME TO EASY BANK----")
        print(f"\nHello {name}")
        print("\n1.) Deposit")
        print("2.) Withdraw")
        print("3.) Check Balance")
        print("4.) Withdraw with Fee (18)")
        print("5.) Exit")

        choice = input("\nPlease choose from 1-5: ")

        if choice == "1":
            amount = int(input("\nPlease input the amount you want to deposit: "))
            account.deposit(amount)
            print(f"You have deposited {amount}")

        elif choice == "2":
            amount = int(input("\nPlease input the amount you want to withdraw: "))
            accn = input("\nPlease Enter your Account Number to continue: ")

            if accn == acc_number:
                account.withdraw(amount)
                print(f"You have withdrawn {amount}")
            else:
                print("\nInvalid Account Number")

        elif choice == "3":
            account.check_balance()

        elif choice == "4":
            amount = int(input("\nPlease input the amount you want to withdraw: "))
            accn = input("\nPlease Enter your Account Number to continue: ")

            if accn == acc_number:
                account.withdraw_with_fee(amount)
                print(f"You have withdrawn {amount} with fee of 18")
                account.check_balance()
            else:
                print("\nInvalid Account Number")

        elif choice == "5":
            print("\nThank you for banking with us!")
            return

      
        while True:
            print("\nDo you want to have another transaction? (y/n)")
            input2 = input("\nPlease type y for yes and n for no: ").strip().lower()

            if input2 == "y":
                break
            elif input2 == "n":
                print("\nThank you for banking with us!")
                return
            else:
                print("\nInvalid input, please type y or n.")


if __name__ == "__main__":
    main()