import sqlite3

# ==========================================
# DATABASE CONNECTION
# ==========================================

conn = sqlite3.connect("items.db", check_same_thread=False)
cursor = conn.cursor()

# ==========================================
# CREATE ITEMS TABLE
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS items(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name TEXT NOT NULL,
    category TEXT,
    location TEXT,
    notes TEXT,
    image_path TEXT
)
""")

# ==========================================
# CREATE USERS TABLE
# ==========================================

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

conn.commit()

# ==========================================
# USER FUNCTIONS
# ==========================================

def create_users_table():

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    conn.commit()


def register_user(username, password):

    try:

        cursor.execute(
            "INSERT INTO users(username, password) VALUES(?, ?)",
            (username, password)
        )

        conn.commit()

        return True

    except sqlite3.IntegrityError:

        return False


def login_user(username, password):

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )

    return cursor.fetchone()

# ==========================================
# ITEM FUNCTIONS
# ==========================================

def save_item(item_name, category, location, notes, image_path):

    cursor.execute(
        """
        INSERT INTO items
        (item_name, category, location, notes, image_path)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            item_name,
            category,
            location,
            notes,
            image_path
        )
    )

    conn.commit()


def search_item(item_name):

    cursor.execute(
        "SELECT * FROM items WHERE item_name=?",
        (item_name,)
    )

    return cursor.fetchone()


def get_all_items():

    cursor.execute(
        "SELECT * FROM items ORDER BY id DESC"
    )

    return cursor.fetchall()


def get_total_items():

    cursor.execute(
        "SELECT COUNT(*) FROM items"
    )

    result = cursor.fetchone()

    return result[0]


def update_item(item_id, category, location, notes):

    cursor.execute(
        """
        UPDATE items
        SET category=?,
            location=?,
            notes=?
        WHERE id=?
        """,
        (
            category,
            location,
            notes,
            item_id
        )
    )

    conn.commit()


def delete_item(item_id):

    cursor.execute(
        "DELETE FROM items WHERE id=?",
        (item_id,)
    )

    conn.commit()


# ==========================================
# CLOSE DATABASE (OPTIONAL)
# ==========================================

def close_database():

    conn.commit()

    conn.close()