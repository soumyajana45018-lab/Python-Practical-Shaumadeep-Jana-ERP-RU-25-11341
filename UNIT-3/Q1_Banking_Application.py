# Name: Shaumadeep Jana
# Roll Number: ERP-RU-25-11341
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, name, balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        self._account_number = account_number
        self.name = name
        self.__balance = float(balance)
        self.transaction_history = ["Account opened"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and 6 <= len(number) <= 12

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.transaction_history.append(f"Deposited: {amount:.2f}")
        print("Deposit successful.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")
        elif amount > self.__balance:
            print("Insufficient balance. Overdraft not allowed.")
        else:
            self.__balance -= amount
            self.transaction_history.append(f"Withdrawn: {amount:.2f}")
            print("Withdrawal successful.")

    def transfer(self, other, amount):
        if amount <= 0 or amount > self.__balance:
            print("Transfer failed: invalid amount or insufficient balance.")
            return
        self.__balance -= amount
        other.__balance += amount
        self.transaction_history.append(f"Transferred {amount:.2f} to {other._account_number}")
        other.transaction_history.append(f"Received {amount:.2f} from {self._account_number}")
        print("Transfer successful.")

    def show_details(self):
        print(f"\nAccount: {self._account_number} | Name: {self.name}")
        print(f"Balance: Rs. {self.__balance:.2f}")
        print("Transactions:", self.transaction_history)

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated.")

def main():
    accounts = {}
    while True:
        print("\n1.Create account 2.Deposit 3.Withdraw 4.Transfer")
        print("5.Show account 6.Update interest rate 7.Show total accounts 0.Exit")
        choice = input("Choose: ")
        if choice == "1":
            number = input("6-12 digit account number: ")
            name = input("Account holder name: ")
            try:
                accounts[number] = BankAccount(number, name, float(input("Opening balance: ")))
                print("Account created.")
            except ValueError as error:
                print(error)
        elif choice in ("2", "3", "5"):
            number = input("Account number: ")
            account = accounts.get(number)
            if not account:
                print("Account not found.")
            elif choice == "2":
                account.deposit(float(input("Amount: ")))
            elif choice == "3":
                account.withdraw(float(input("Amount: ")))
            else:
                account.show_details()
        elif choice == "4":
            sender = accounts.get(input("Sender account number: "))
            receiver = accounts.get(input("Receiver account number: "))
            if sender and receiver:
                sender.transfer(receiver, float(input("Amount: ")))
            else:
                print("One or both accounts were not found.")
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New annual rate (e.g. 0.05): ")))
        elif choice == "7":
            print("Total accounts:", BankAccount.total_accounts)
        elif choice == "0":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
