from db import get_db_connection

def borrow_book(user_id, book_id):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("INSERT INTO BorrowedBooks (user_id, book_id) VALUES (%s,%s)", (user_id,book_id))
    cursor.execute("UPDATE Books SET copies_avail=copies_avail-1 WHERE id=%s", (book_id,))
    db.commit()
    cursor.close()
    db.close()

def return_book(borrow_id, book_id):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("UPDATE BorrowedBooks SET status='returned', return_date=NOW() WHERE id=%s", (borrow_id,))
    cursor.execute("UPDATE Books SET copies_avail=copies_avail+1 WHERE id=%s", (book_id,))
    db.commit()
    cursor.close()
    db.close()

def get_all_borrowed_books():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT bb.id, bb.borrow_date, bb.return_date, bb.status,
               u.name as user_name, u.email as user_email,
               b.title as book_title, b.author as book_author
        FROM BorrowedBooks bb
        JOIN Users u ON bb.user_id = u.id
        JOIN Books b ON bb.book_id = b.id
        ORDER BY bb.borrow_date DESC
    """)
    borrowed = cursor.fetchall()
    cursor.close()
    db.close()
    return borrowed

def get_user_borrowed_books(user_id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)
    cursor.execute("""
        SELECT bb.id, bb.book_id, bb.borrow_date, bb.return_date, bb.status,
               b.title, b.author, b.isbn
        FROM BorrowedBooks bb
        JOIN Books b ON bb.book_id = b.id
        WHERE bb.user_id = %s
        ORDER BY bb.borrow_date DESC
    """, (user_id,))
    borrowed = cursor.fetchall()
    cursor.close()
    db.close()
    return borrowed

def get_borrowed_count():
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM BorrowedBooks WHERE status='borrowed'")
    count = cursor.fetchone()[0]
    cursor.close()
    db.close()
    return count

def get_returned_count():
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM BorrowedBooks WHERE status='returned'")
    count = cursor.fetchone()[0]
    cursor.close()
    db.close()
    return count

def check_already_borrowed(user_id, book_id):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT COUNT(*) FROM BorrowedBooks WHERE user_id=%s AND book_id=%s AND status='borrowed'", (user_id, book_id))
    count = cursor.fetchone()[0]
    cursor.close()
    db.close()
    return count > 0
