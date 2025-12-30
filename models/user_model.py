from db import get_db_connection
import bcrypt

def create_user(name, email, password, role='user'):
    db = get_db_connection()
    cursor = db.cursor()
    hashed_pw = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    cursor.execute(
        "INSERT INTO Users (name,email,password,role) VALUES (%s,%s,%s,%s)",
        (name,email,hashed_pw,role)
    )
    db.commit()
    cursor.close()
    db.close()

def get_user_by_email(email):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Users WHERE email=%s", (email,))
    user = cursor.fetchone()
    cursor.close()
    db.close()
    return user

def get_user_by_id(user_id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Users WHERE id=%s", (user_id,))
    user = cursor.fetchone()
    cursor.close()
    db.close()
    return user

def get_all_users(page=1, per_page=10):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    offset = (page - 1) * per_page
    cursor.execute("SELECT id, name, email, role, created_at FROM Users LIMIT %s OFFSET %s", (per_page, offset))
    users = cursor.fetchall()
    cursor.close()
    db.close()
    return users

def get_users_count():
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM Users")
    count = cursor.fetchone()[0]
    cursor.close()
    db.close()
    return count

def delete_user(user_id):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM Users WHERE id=%s", (user_id,))
    db.commit()
    cursor.close()
    db.close()
