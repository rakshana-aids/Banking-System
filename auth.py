import random
from database import get_connection


# Generate Unique Account Number
def generate_account_number():
    conn = get_connection()
    cursor = conn.cursor()

    while True:
        account_no = str(random.randint(100000, 999999))
        cursor.execute(
            "SELECT * FROM accounts WHERE account_no=?",
            (account_no,)
        )

        if cursor.fetchone() is None:
            conn.close()
            return account_no


# Register New Account
def register():
    conn = get_connection()
    cursor = conn.cursor()

    print("\n===== CREATE ACCOUNT =====")

    name = input("Enter Name : ")

    while True:
        pin = input("Create 4-digit PIN : ")

        if len(pin) == 4 and pin.isdigit():
            break

        print("PIN must contain exactly 4 digits.")

    mobile = input("Enter Mobile Number : ")
    email = input("Enter Email : ")

    while True:
        try:
            balance = float(input("Initial Deposit : ₹"))

            if balance >= 0:
                break

            print("Amount cannot be negative.")

        except ValueError:
            print("Invalid Amount.")

    account_no = generate_account_number()

    cursor.execute("""
        INSERT INTO accounts
        VALUES(?,?,?,?,?,?)
    """, (
        account_no,
        name,
        pin,
        balance,
        mobile,
        email
    ))

    conn.commit()
    conn.close()

    print("\nAccount Created Successfully!")
    print("Your Account Number :", account_no)


# Login
def login():

    conn = get_connection()
    cursor = conn.cursor()

    print("\n===== LOGIN =====")

    account_no = input("Account Number : ")
    pin = input("PIN : ")

    cursor.execute("""
        SELECT * FROM accounts
        WHERE account_no=? AND pin=?
    """, (account_no, pin))

    user = cursor.fetchone()

    conn.close()

    if user:
        print("\nLogin Successful")
        return account_no

    else:
        print("\nInvalid Account Number or PIN")
        return None