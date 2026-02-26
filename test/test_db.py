import pytest
from app.db import DatabaseManager


def test_database_connection():
    db = DatabaseManager()
    conn = db.get_connection()

    assert conn is not None

    conn.close()


def test_initialize_database():
    """Verify that the users table is created."""

    db = DatabaseManager()
    db.initialize_database()

    conn = db.get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='users'"
    )

    table = cursor.fetchone()

    assert table is not None

    conn.close()


def test_create_user():
    """Verify that a user is inserted into the database."""

    db = DatabaseManager()
    db.initialize_database()

    # Clean table
    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

    db.create_user("Test User", "test@email.com", "password123")

    conn = db.get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE name = ?",
        ("Test User",)
    )

    user = cursor.fetchone()

    assert user is not None

    conn.close()


def test_create_user_short_password():
    """Verify password validation."""

    db = DatabaseManager()
    db.initialize_database()

    with pytest.raises(ValueError):
        db.create_user("User", "user@email.com", "short")


def get_all_users(self, sort_by: str = "name", order: str = "ASC") -> list[tuple]:
    """Retrieve all users from the database with sorting."""

    conn = self.get_connection()
    cursor = conn.cursor()

    if sort_by not in ("name", "email"):
        sort_by = "name"

    if order not in ("ASC", "DESC"):
        order = "ASC"

    query = f"SELECT * FROM users ORDER BY {sort_by} {order}"

    cursor.execute(query)

    users = cursor.fetchall()
    conn.close()

    return users


def test_update_user():
    """Verify that user data is updated."""

    db = DatabaseManager()
    db.initialize_database()

    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

    db.create_user("Old Name", "old@email.com", "password123")

    users = db.get_all_users()
    user_id = users[0][0]

    db.update_user(user_id, "New Name", "new@email.com")

    updated_users = db.get_all_users()

    assert updated_users[0][1] == "New Name"


def test_delete_user():
    """Verify that a user is removed."""

    db = DatabaseManager()
    db.initialize_database()

    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

    db.create_user("User To Delete", "delete@email.com", "password123")

    users = db.get_all_users()
    user_id = users[0][0]

    db.delete_user(user_id)

    remaining_users = db.get_all_users()

    assert len(remaining_users) == 0

def test_users_sorted_by_name_asc():
    db = DatabaseManager()
    db.initialize_database()

    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

    db.create_user("Charlie", "c@email.com", "password123")
    db.create_user("Alice", "a@email.com", "password123")
    db.create_user("Bob", "b@email.com", "password123")

    users = db.get_all_users(order="ASC")

    names = [user[1] for user in users]

    assert names == sorted(names)

def test_users_sorted_by_name_desc():
    db = DatabaseManager()
    db.initialize_database()

    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

    db.create_user("Charlie", "c@email.com", "password123")
    db.create_user("Alice", "a@email.com", "password123")
    db.create_user("Bob", "b@email.com", "password123")

    users = db.get_all_users(order="DESC")

    names = [user[1] for user in users]

    assert names == sorted(names, reverse=True)

def test_users_sorted_by_email_asc():
    db = DatabaseManager()
    db.initialize_database()

    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

    db.create_user("User1", "z@email.com", "password123")
    db.create_user("User2", "a@email.com", "password123")
    db.create_user("User3", "m@email.com", "password123")

    users = db.get_all_users(sort_by="email", order="ASC")

    emails = [user[2] for user in users]

    assert emails == sorted(emails)

def test_users_sorted_by_email_desc():
    db = DatabaseManager()
    db.initialize_database()

    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

    db.create_user("User1", "z@email.com", "password123")
    db.create_user("User2", "a@email.com", "password123")
    db.create_user("User3", "m@email.com", "password123")

    users = db.get_all_users(sort_by="email", order="DESC")

    emails = [user[2] for user in users]

    assert emails == sorted(emails, reverse=True)

def test_search_users():
    """Verify searching users by name."""

    from app.db import DatabaseManager

    db = DatabaseManager()
    db.initialize_database()

    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

    db.create_user("Alice", "alice@email.com", "password123")
    db.create_user("Bob", "bob@email.com", "password123")
    db.create_user("Alicia", "alicia@email.com", "password123")

    results = db.search_users("Ali")

    assert len(results) == 2

def test_timestamps_created():
    """Verify created_at and updated_at columns."""

    from app.db import DatabaseManager

    db = DatabaseManager()
    db.initialize_database()

    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

    db.create_user("Timestamp User", "time@email.com", "password123")

    users = db.get_all_users()
    user = users[0]

    created_at = user[4]
    updated_at = user[5]

    assert created_at is not None
    assert updated_at is not None

def test_updated_timestamp_changes():
    """Verify updated_at changes after update."""

    from app.db import DatabaseManager
    import time

    db = DatabaseManager()
    db.initialize_database()

    conn = db.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users")
    conn.commit()
    conn.close()

    db.create_user("Old Name", "old@email.com", "password123")

    users = db.get_all_users()
    user_id = users[0][0]
    old_updated_at = users[0][5]

    time.sleep(1)

    db.update_user(user_id, "New Name", "new@email.com")

    updated_users = db.get_all_users()
    new_updated_at = updated_users[0][5]

    assert old_updated_at != new_updated_at