from db.connection import Database
import mysql.connector

class User:
    def create_user(self, name, email):
        db = Database()
        try:
            db.cursor.execute(
                "INSERT INTO users (name, email) VALUES (%s, %s)",
                (name, email)
            )
            db.commit()

            user_id = db.cursor.lastrowid  
            print(f"User created successfully. Your User ID is: {user_id}")

        except mysql.connector.IntegrityError:
            print("Email already exists")

        finally:
            db.close()