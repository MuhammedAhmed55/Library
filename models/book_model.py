from db import get_db_connection

def add_book(title, author, isbn, copies_total):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO Books (title,author,isbn,copies_total,copies_avail) VALUES (%s,%s,%s,%s,%s)",
        (title,author,isbn,copies_total,copies_total)
    )
    db.commit()
    cursor.close()
    db.close()

def get_all_books():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Books")
    books = cursor.fetchall()
    cursor.close()
    db.close()
    return books

def get_book(book_id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Books WHERE id=%s", (book_id,))
    book = cursor.fetchone()
    cursor.close()
    db.close()
    return book

def update_book(book_id, title, author, isbn, copies_total, copies_avail):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute(
        "UPDATE Books SET title=%s, author=%s, isbn=%s, copies_total=%s, copies_avail=%s WHERE id=%s",
        (title,author,isbn,copies_total,copies_avail,book_id)
    )
    db.commit()
    cursor.close()
    db.close()

def delete_book(book_id):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM Books WHERE id=%s", (book_id,))
    db.commit()
    cursor.close()
    db.close()

def get_books_count():
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM Books")
    count = cursor.fetchone()[0]
    cursor.close()
    db.close()
    return count
