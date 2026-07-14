import sqlite3
from config import DATABASE_NAME


def connect():
    return sqlite3.connect(DATABASE_NAME)


# ساخت جدول‌ها
def create_tables():

    db = connect()
    cursor = db.cursor()


    # کاربران
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT,
        received_config INTEGER DEFAULT 0
    )
    """)


    # کانفیگ‌ها
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS configs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        config TEXT NOT NULL,
        used INTEGER DEFAULT 0,
        user_id INTEGER
    )
    """)


    db.commit()
    db.close()



# اضافه کردن کاربر
def add_user(user_id, username):

    db = connect()
    cursor = db.cursor()

    cursor.execute(
        """
        INSERT OR IGNORE INTO users(id, username)
        VALUES (?, ?)
        """,
        (user_id, username)
    )

    db.commit()
    db.close()



# اضافه کردن کانفیگ
def add_config(config):

    db = connect()
    cursor = db.cursor()

    cursor.execute(
        """
        INSERT INTO configs(config)
        VALUES (?)
        """,
        (config,)
    )

    db.commit()
    db.close()



# گرفتن یک کانفیگ آزاد
def get_free_config():

    db = connect()
    cursor = db.cursor()

    cursor.execute(
        """
        SELECT id, config
        FROM configs
        WHERE used = 0
        LIMIT 1
        """
    )

    result = cursor.fetchone()

    db.close()

    return result



# مصرف کردن کانفیگ
def use_config(config_id, user_id):

    db = connect()
    cursor = db.cursor()

    cursor.execute(
        """
        UPDATE configs
        SET used = 1, user_id = ?
        WHERE id = ?
        """,
        (user_id, config_id)
    )


    cursor.execute(
        """
        UPDATE users
        SET received_config = 1
        WHERE id = ?
        """,
        (user_id,)
    )


    db.commit()
    db.close()



# بررسی اینکه کاربر قبلاً گرفته یا نه
def has_received(user_id):

    db = connect()
    cursor = db.cursor()

    cursor.execute(
        """
        SELECT received_config
        FROM users
        WHERE id = ?
        """,
        (user_id,)
    )

    result = cursor.fetchone()

    db.close()


    if result:
        return result[0] == 1

    return False



# تعداد کانفیگ‌های باقی‌مانده
def count_configs():

    db = connect()
    cursor = db.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM configs
        WHERE used = 0
        """
    )

    count = cursor.fetchone()[0]

    db.close()

    return count