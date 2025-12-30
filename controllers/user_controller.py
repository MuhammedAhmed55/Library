from flask import Blueprint, render_template, session, redirect, url_for
from models.book_model import get_all_books, get_book
from models.borrowed_model import borrow_book, return_book, get_user_borrowed_books, check_already_borrowed

user_bp = Blueprint('user', __name__)

@user_bp.route("/user/dashboard")
def dashboard():
    books = get_all_books()
    return render_template("user/dashboard.html", books=books)

@user_bp.route("/user/book/<int:id>")
def book_detail(id):
    book = get_book(id)
    already_borrowed = False
    if 'user_id' in session:
        already_borrowed = check_already_borrowed(session['user_id'], id)
    return render_template("user/book_detail.html", book=book, already_borrowed=already_borrowed)

@user_bp.route("/user/borrow/<int:id>")
def borrow(id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    if not check_already_borrowed(session['user_id'], id):
        book = get_book(id)
        if book['copies_avail'] > 0:
            borrow_book(session['user_id'], id)
    return redirect(url_for('user.dashboard'))

@user_bp.route("/user/my_books")
def my_books():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    borrowed_books = get_user_borrowed_books(session['user_id'])
    return render_template("user/my_books.html", borrowed_books=borrowed_books)

@user_bp.route("/user/return/<int:borrow_id>/<int:book_id>")
def return_book_page(borrow_id, book_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    return_book(borrow_id, book_id)
    return redirect(url_for('user.my_books'))
