from database import get_connection
from datetime import datetime


# Save Transaction
def add_transaction(account_no, trans_type, amount):
    conn = get_connection()
    cursor = conn.cursor()

    date_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    cursor.execute("""
        INSERT INTO transactions(account_no, type, amount, date_time)
        VALUES(?,?,?,?)
    """, (account_no, trans_type, amount, date_time))

    conn.commit()
    conn.close()


# Check Balance
def check_balance(account_no):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT balance FROM accounts WHERE account_no=?",
        (account_no,)
    )

    balance = cursor.fetchone()[0]

    conn.close()

    print(f"\nAvailable Balance : ₹{balance:.2f}")


# Deposit Money
def deposit(account_no):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        amount = float(input("Enter Deposit Amount : ₹"))

        if amount <= 0:
            print("Invalid Amount")
            conn.close()
            return

        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE account_no=?",
            (amount, account_no)
        )

        conn.commit()
        conn.close()

        add_transaction(account_no, "Deposit", amount)

        print("Deposit Successful!")

    except ValueError:
        print("Invalid Amount")


# Withdraw Money
def withdraw(account_no):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        amount = float(input("Enter Withdraw Amount : ₹"))

        cursor.execute(
            "SELECT balance FROM accounts WHERE account_no=?",
            (account_no,)
        )

        balance = cursor.fetchone()[0]

        if amount <= 0:
            print("Invalid Amount")

        elif amount > balance:
            print("Insufficient Balance")

        else:
            cursor.execute(
                "UPDATE accounts SET balance = balance - ? WHERE account_no=?",
                (amount, account_no)
            )

            conn.commit()

            add_transaction(account_no, "Withdraw", amount)

            print("Withdrawal Successful!")

        conn.close()

    except ValueError:
        print("Invalid Amount")


# Transaction History
def transaction_history(account_no):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT type, amount, date_time
        FROM transactions
        WHERE account_no=?
        ORDER BY id DESC
    """, (account_no,))

    records = cursor.fetchall()

    conn.close()

    print("\n===== TRANSACTION HISTORY =====")

    if not records:
        print("No Transactions Found")
        return

    for t_type, amount, date_time in records:
        print(f"{date_time} | {t_type:<10} | ₹{amount:.2f}")