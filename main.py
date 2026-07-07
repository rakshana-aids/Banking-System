from auth import register, login
from transaction import (
    deposit,
    withdraw,
    check_balance,
    transaction_history
)

from account import (
    transfer_money,
    change_pin,
    update_profile,
    view_profile
)

# Create database automatically
import database


def banking_menu(account_no):
    while True:
        print("\n" + "=" * 40)
        print("         BANKING SYSTEM")
        print("=" * 40)
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transfer Money")
        print("5. Transaction History")
        print("6. View Profile")
        print("7. Update Profile")
        print("8. Change PIN")
        print("9. Logout")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            check_balance(account_no)

        elif choice == "2":
            deposit(account_no)

        elif choice == "3":
            withdraw(account_no)

        elif choice == "4":
            transfer_money(account_no)

        elif choice == "5":
            transaction_history(account_no)

        elif choice == "6":
            view_profile(account_no)

        elif choice == "7":
            update_profile(account_no)

        elif choice == "8":
            change_pin(account_no)

        elif choice == "9":
            print("\nLogged Out Successfully.")
            break

        else:
            print("Invalid Choice!")


def main():
    while True:

        print("\n" + "=" * 40)
        print("      BANK MANAGEMENT SYSTEM")
        print("=" * 40)

        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            register()

        elif choice == "2":
            account_no = login()

            if account_no:
                banking_menu(account_no)

        elif choice == "3":
            print("\nThank You For Banking With Us!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()