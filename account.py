from database import get_connection
from transaction import add_transaction


# View Account Details
def view_profile(account_no):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT account_no, name, mobile, email, balance
        FROM accounts
        WHERE account_no=?
    """, (account_no,))

    user = cursor.fetchone()
    conn.close()

    if user:
        print("\n===== ACCOUNT DETAILS =====")
        print(f"Account Number : {user[0]}")
        print(f"Name           : {user[1]}")
        print(f"Mobile         : {user[2]}")
        print(f"Email          : {user[3]}")
        print(f"Balance        : ₹{user[4]:.2f}")


# Transfer Money
def transfer_money(account_no):
    conn = get_connection()
    cursor = conn.cursor()

    receiver = input("Enter Receiver Account Number: ")

    if receiver == account_no:
        print("You cannot transfer money to your own account.")
        conn.close()
        return

    cursor.execute(
        "SELECT balance FROM accounts WHERE account_no=?",
        (account_no,)
    )
    sender = cursor.fetchone()

    cursor.execute(
        "SELECT * FROM accounts WHERE account_no=?",
        (receiver,)
    )
    receiver_data = cursor.fetchone()

    if receiver_data is None:
        print("Receiver account not found.")
        conn.close()
        return

    try:
        amount = float(input("Enter Amount: ₹"))

        if amount <= 0:
            print("Invalid Amount.")
            conn.close()
            return

        if amount > sender[0]:
            print("Insufficient Balance.")
            conn.close()
            return

        cursor.execute(
            "UPDATE accounts SET balance = balance - ? WHERE account_no=?",
            (amount, account_no)
        )

        cursor.execute(
            "UPDATE accounts SET balance = balance + ? WHERE account_no=?",
            (amount, receiver)
        )

        conn.commit()
        conn.close()

        add_transaction(account_no, "Transfer Sent", amount)
        add_transaction(receiver, "Transfer Received", amount)

        print("Transfer Successful!")

    except ValueError:
        print("Invalid Amount")
        conn.close()


# Change PIN
def change_pin(account_no):
    conn = get_connection()
    cursor = conn.cursor()

    old_pin = input("Enter Current PIN: ")

    cursor.execute(
        "SELECT pin FROM accounts WHERE account_no=?",
        (account_no,)
    )

    current_pin = cursor.fetchone()[0]

    if old_pin != current_pin:
        print("Incorrect Current PIN.")
        conn.close()
        return

    while True:
        new_pin = input("Enter New 4-digit PIN: ")

        if len(new_pin) == 4 and new_pin.isdigit():
            break

        print("PIN must be exactly 4 digits.")

    cursor.execute(
        "UPDATE accounts SET pin=? WHERE account_no=?",
        (new_pin, account_no)
    )

    conn.commit()
    conn.close()

    print("PIN Changed Successfully!")


# Update Profile
def update_profile(account_no):
    conn = get_connection()
    cursor = conn.cursor()

    name = input("Enter New Name: ")
    mobile = input("Enter New Mobile: ")
    email = input("Enter New Email: ")

    cursor.execute("""
        UPDATE accounts
        SET name=?, mobile=?, email=?
        WHERE account_no=?
    """, (name, mobile, email, account_no))

    conn.commit()
    conn.close()

    print("Profile Updated Successfully!")