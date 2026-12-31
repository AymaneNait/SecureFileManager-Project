import json
import sqlite3

from app.cryptography.custom_crypt import CustomCrypt

def connect_database():
    connection = sqlite3.connect("secure_file_manager.db")

# activates foreign key protection
    connection.execute("PRAGMA foreign_keys = ON")
    return connection



def create_tables():
    connection = connect_database()
# allows us to execute SQL commands
    cursor = connection.cursor()

    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            first_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            gender TEXT NOT NULL CHECK (gender IN ('Male', 'Female')),
            current_password TEXT NOT NULL,
            previous_password TEXT
        )
    """)
    # SQLite does not support ENUM as a native data type.Therefore,
    # I used a CHECK constraint to restrict the accepted values for the gender column to either 'Male' or 'Female'.
   
   
    # Create accounts table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            encryption_key TEXT NOT NULL,
            salt TEXT NOT NULL,
            type TEXT NOT NULL CHECK (type IN ('current', 'previous')),
            user_id INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    connection.commit()
    connection.close()


def add_user(
    name: str,
    first_name: str,
    email: str,
    gender: str,
    password: str
) -> None:
    """Create a user and save their encrypted password."""

    connection = connect_database()
    cursor = connection.cursor()

    # Encrypt the user's password
    encrypted_password, encryption_key, salt = CustomCrypt().crypt(password)

    # We use Parameterized Query SQL queries with placeholders to prevent
    # SQL Injection attacks
    # by separating SQL instructions from user input
    cursor.execute("""
        INSERT INTO users (name, first_name, email, gender, current_password)
        VALUES (?, ?, ?, ?, ?)
    """, (name, first_name, email, gender, encrypted_password))

    # Get the ID of the newly created user
    user_id = cursor.lastrowid

    # Save the encryption information
    cursor.execute("""
        INSERT INTO accounts (encryption_key, salt, type, user_id)
        VALUES (?, ?, ?, ?)
    """, (json.dumps(encryption_key), salt, "current", user_id))

    connection.commit()
    connection.close()



def get_users():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM users")

# Gets all returned records
    users = cursor.fetchall()

    connection.close()

    return users



def get_user_by_email(email):
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()

    connection.close()

    return user



def add_account(
    encryption_key: tuple[int, ...],
    salt: str,
    account_type: str,
    user_id: int
# It doesn't return a value... it saves information in the database
) -> None:
    """Save encryption information for a user account."""

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO accounts (encryption_key, salt, type, user_id)
        VALUES (?, ?, ?, ?)
    """
         # converts the tuple into JSON text          
        , (json.dumps(encryption_key), salt, account_type, user_id))

    connection.commit()
    connection.close()


# Then next function we gonna need it When a user logs in
# we'll need their encryption key and salt to recover and verify their password
def get_account(
    user_id: int,
    account_type: str
) -> tuple | None:
    """Retrieve encryption information for a user account"""

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM accounts
        WHERE user_id = ? AND type = ?
    """, (user_id, account_type))

    account = cursor.fetchone()
    connection.close()

    return account



def update_user_password(
    user_id: int,
    new_password: str,
    encryption_key: tuple[int, ...],
    salt: str
) -> None:
    """Update a user's password and its encryption information."""

    connection = connect_database()
    cursor = connection.cursor()

    # Move the current password to the previous password
    cursor.execute("""
        UPDATE users
        SET previous_password = current_password,
            current_password = ?
        WHERE id = ?
    """, (new_password, user_id))

    # Remove the older previous encryption information
    cursor.execute("""
        DELETE FROM accounts
        WHERE user_id = ? AND type = ?
    """, (user_id, "previous"))

    # Move the current encryption information to previous
    cursor.execute("""
        UPDATE accounts
        SET type = ?
        WHERE user_id = ? AND type = ?
    """, ("previous", user_id, "current"))

    # Save the new current encryption information
    cursor.execute("""
        INSERT INTO accounts (encryption_key, salt, type, user_id)
        VALUES (?, ?, ?, ?)
    """, (json.dumps(encryption_key), salt, "current", user_id))

    connection.commit()
    connection.close()



def delete_user(user_id: int) -> None:
    """Delete a user and their encryption information."""

    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM accounts WHERE user_id = ?",
        (user_id,)
    )

    cursor.execute(
        "DELETE FROM users WHERE id = ?",
        (user_id,)
    )
# we delete from accounts first
# Because accounts.user_id references users.id through a foreign key.

    connection.commit()
    connection.close()