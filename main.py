from models.user import User
from services.banking_service import BankingService
from models.account import SavingsAccount, CurrentAccount

service = BankingService()

def menu():
    while True:
        print("\n--- Banking System ---")
        print("1. Create User")
        print("2. Create Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Transfer")
        print("6. Apply Interest")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            name = input("Name: ")
            email = input("Email: ")
            User().create_user(name, email)

        elif choice == "2":
            user_id = int(input("User ID: "))
            acc_type = input("Type (savings/current): ").lower()
            service.create_account(user_id, acc_type)

        elif choice == "3":
            acc = int(input("Account ID: "))
            amt = float(input("Amount: "))
            service.deposit(acc, amt)

        elif choice == "4":
            acc = int(input("Account ID: "))
            amt = float(input("Amount: "))
            service.withdraw(acc, amt)

        elif choice == "5":
            f = int(input("From Account: "))
            t = int(input("To Account: "))
            amt = float(input("Amount: "))
            service.transfer(f, t, amt)

        elif choice == "6":
            acc = int(input("Account ID: "))
            acc_type = input("Type (savings/current): ").lower()

            if acc_type == "savings":
                SavingsAccount(acc).apply_interest()
            else:
                CurrentAccount(acc).apply_interest()

        elif choice == "7":
            break

        else:
            print("Invalid choice")

if __name__ == "__main__":
    menu()