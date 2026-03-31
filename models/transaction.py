from db.connection import Database

class Transaction:
    def log(self, from_acc, to_acc, amount, t_type, status):
        db = Database()
        db.cursor.execute("""
            INSERT INTO transactions (from_account, to_account, amount, transaction_type, status)
            VALUES (%s, %s, %s, %s, %s)
        """, (from_acc, to_acc, amount, t_type, status))
        db.commit()
        db.close()