from db.connection import Database

class Account:
    def __init__(self, account_id):
        self.account_id = account_id

    def get_balance(self):
        db = Database()
        db.cursor.execute(
            "SELECT balance FROM accounts WHERE account_id = %s",
            (self.account_id,)
        )
        result = db.cursor.fetchone()
        db.close()

        if result:
            return result[0]
        return None


class SavingsAccount(Account):
    def apply_interest(self):
        db = Database()
        db.cursor.execute(
            "UPDATE accounts SET balance = balance * 1.04 WHERE account_id = %s",
            (self.account_id,)
        )
        db.commit()
        db.close()
        print("Interest applied (Savings)")


class CurrentAccount(Account):
    def apply_interest(self):
        print("No interest for current account")