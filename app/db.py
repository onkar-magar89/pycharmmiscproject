import sqlite3
import re
from pathlib import Path
import logging
from datetime import datetime

DB_PATH = Path("database.db")
logger = logging.getLogger(__name__)

class DatabaseManager:
    def __init__(self):
        self.db_path = Path("database.db")

    def get_connection(self) -> sqlite3.Connection:
    # Here I use Docstring
        """Create and return a database connection."""
        return sqlite3.connect(self.db_path)

    def initialize_database(self) -> None:
        """Create tables if they do not exist."""

        logger.info("Initializing Database")

        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE ,
                password TEXT NOT NULL,
                is_protected INTEGER DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("PRAGMA table_info(users)")
        columns = [col[1] for col in cursor.fetchall()]

        if "is_protected" not in columns:
            logger.warning("Adding is_protected column")
            cursor.execute("ALTER TABLE users ADD COLUMN is_protected INTEGER DEFAULT 0")

        if "created_at" not in columns:
            logger.warning("Adding created_at column")
            cursor.execute("ALTER TABLE users ADD COLUMN created_at TEXT DEFAULT CURRENT_TIMESTAMP")

        if "updated_at" not in columns:
            logger.warning("Adding updated_at column")
            cursor.execute("ALTER TABLE users ADD COLUMN updated_at TEXT DEFAULT CURRENT_TIMESTAMP")

        cursor.execute("""
            INSERT OR IGNORE INTO users (id, name, email, password, is_protected)
            VALUES
            (1, 'John', 'johnwick@gmail.com', 'john12345', 1),
            (2, 'Tony', 'tonystark@system.com', 'tony12345', 1),
            (3, 'Peter', 'peterparker@yahoo.com', 'peter12345', 1)
        """)

        conn.commit()
        conn.close()
    # Here I use Type Hints
    def create_user(self,name: str, email: str, password: str):
        """Insert a new user into the database."""

        logger.info(f"Attempting to create user: {email}")

        email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

        if not re.match(email_pattern, email):
            logger.warning("Email validation failed")
            raise ValueError("Invalid email format")

        if len(password) < 8:
            logger.warning("Password Validation Failed")
            raise ValueError("Password must be at least 8 character long")

        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO users (name, email, password, created_at, updated_at)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
            """,
            (name, email, password)
        )

        conn.commit()
        conn.close()

        logger.info(f"User created successfully: {email}")

    def verify_user(self,email: str, password: str) -> bool:
        """
        Verify user credentials.

        Returns:
            bool: True if login successful, False otherwise
        """
        logger.info(f"Login attempt: {email}")

        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email = ? AND password = ?",
            (email, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            logger.info(f"Login successful :{email}")
        else:
            logger.warning(f"Login failed: {email}")

        return user is not None

    def get_all_users(self, sort_by: str = "name", order: str = "ASC") -> list[tuple]:

        allowed_sort_columns = {"name", "email", "created_at"}
        allowed_order = {"ASC", "DESC"}

        if sort_by not in allowed_sort_columns:
            raise ValueError("Invalid sort column")

        if order not in allowed_order:
            raise ValueError("Invalid sort order")

        conn = self.get_connection()
        cursor = conn.cursor()

        query = f"SELECT * FROM users ORDER BY {sort_by} {order}"
        cursor.execute(query)

        users = cursor.fetchall()
        conn.close()

        return users

    def search_users(self, name: str) -> list[tuple]:
        """Search users by name."""

        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE name LIKE ?",
            (f"%{name}%",)
        )

        users = cursor.fetchall()
        conn.close()

        return users

    def delete_user(self,user_id:int ) -> None:
        """Delete a user from the database by ID."""

        logger.warning(f"Deleting user ID: {user_id}")

        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM users WHERE id = ? AND is_protected = 0",
            (user_id,)
        )
        conn.commit()
        conn.close()

    def update_user(self, user_id: int, name: str, email: str) -> None:
        """Update a user from the database by ID"""

        logger.info(f"Updating user ID: {user_id}")

        new_timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        conn = self.get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE users SET name = ?, email = ?, updated_at = ? WHERE id = ?",
            (name, email, new_timestamp, user_id)
        )

        conn.commit()
        conn.close()

