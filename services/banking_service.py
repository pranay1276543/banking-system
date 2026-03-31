from db.connection import Database
from models.transaction import Transaction

class BankingService:

    def create_account(self, user_id, acc_type):
        db = Database()

        # Check if user exists
        db.cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id,))
        if not db.cursor.fetchone():
            print("User does not exist")
            db.close()
            return

        db.cursor.execute(
            "INSERT INTO accounts (user_id, account_type) VALUES (%s, %s)",
            (user_id, acc_type)
        )

        db.commit()

        account_id = db.cursor.lastrowid
        print(f"Account created successfully. Account ID: {account_id}")

        db.close()

    def deposit(self, account_id, amount):
        db = Database()

        db.cursor.execute("SELECT * FROM accounts WHERE account_id = %s", (account_id,))
        if not db.cursor.fetchone():
            print("Account not found")
            db.close()
            return

        db.cursor.execute(
            "UPDATE accounts SET balance = balance + %s WHERE account_id = %s",
            (amount, account_id)
        )

        Transaction().log(None, account_id, amount, "DEPOSIT", "SUCCESS")

        db.commit()
        db.close()
        print("Deposit successful")

    def withdraw(self, account_id, amount):
        db = Database()

        db.cursor.execute(
            "SELECT balance FROM accounts WHERE account_id = %s",
            (account_id,)
        )
        result = db.cursor.fetchone()

        if not result:
            print("Account not found")
            db.close()
            return

        balance = result[0]

        if balance < amount:
            print("Insufficient balance")
            db.close()
            return

        db.cursor.execute(
            "UPDATE accounts SET balance = balance - %s WHERE account_id = %s",
            (amount, account_id)
        )

        Transaction().log(account_id, None, amount, "WITHDRAW", "SUCCESS")

        db.commit()
        db.close()
        print("Withdrawal successful")

    def transfer(self, from_acc, to_acc, amount):
        db = Database()

        try:
            db.conn.start_transaction()

            db.cursor.execute(
                "SELECT balance FROM accounts WHERE account_id = %s FOR UPDATE",
                (from_acc,)
            )
            result = db.cursor.fetchone()

            if not result:
                raise Exception("Sender account not found")

            balance = result[0]

            if balance < amount:
                raise Exception("Insufficient balance")

            if from_acc == to_acc:
                raise Exception("Same account transfer not allowed")

            db.cursor.execute(
                "UPDATE accounts SET balance = balance - %s WHERE account_id = %s",
                (amount, from_acc)
            )

            db.cursor.execute(
                "UPDATE accounts SET balance = balance + %s WHERE account_id = %s",
                (amount, to_acc)
            )

            Transaction().log(from_acc, to_acc, amount, "TRANSFER", "SUCCESS")

            db.commit()
            print("Transfer successful")

        except Exception as e:
            db.rollback()
            print("Transaction failed:", e)

        finally:
            db.close()