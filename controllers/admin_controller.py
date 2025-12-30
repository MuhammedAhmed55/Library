from flask import Blueprint, render_template, request, redirect, url_for
from models.book_model import add_book, get_all_books, get_book, update_book, delete_book, get_books_count
from models.user_model import get_all_users, get_users_count, get_user_by_id, delete_user
from models.borrowed_model import get_all_borrowed_books, get_borrowed_count, get_returned_count

admin_bp = Blueprint('admin', __name__)

@admin_bp.route("/admin/dashboard")
def dashboard():
    total_books = get_books_count()
    total_users = get_users_count()
    borrowed = get_borrowed_count()
    returned = get_returned_count()
    return render_template("admin/dashboard.html", 
                           total_books=total_books, 
                           total_users=total_users,
                           borrowed=borrowed,
                           returned=returned)

@admin_bp.route("/admin/books")
def books_page():
    page = request.args.get('page', 1, type=int)
    books = get_all_books()
    return render_template("admin/books.html", books=books, page=page)

@admin_bp.route("/admin/add_book", methods=["GET","POST"])
def add_book_page():
    if request.method=="POST":
        add_book(
            request.form['title'],
            request.form['author'],
            request.form['isbn'],
            int(request.form['copies_total'])
        )
        return redirect(url_for('admin.books_page'))
    return render_template("admin/add_book.html")

@admin_bp.route("/admin/edit_book/<int:id>", methods=["GET","POST"])
def edit_book_page(id):
    book = get_book(id)
    if request.method=="POST":
        update_book(
            id,
            request.form['title'],
            request.form['author'],
            request.form['isbn'],
            int(request.form['copies_total']),
            int(request.form['copies_avail'])
        )
        return redirect(url_for('admin.books_page'))
    return render_template("admin/edit_book.html", book=book)

@admin_bp.route("/admin/delete_book/<int:id>")
def delete_book_page(id):
    delete_book(id)
    return redirect(url_for('admin.books_page'))

@admin_bp.route("/admin/users")
def users_page():
    page = request.args.get('page', 1, type=int)
    per_page = 10
    users = get_all_users(page, per_page)
    total_users = get_users_count()
    total_pages = (total_users + per_page - 1) // per_page
    return render_template("admin/users.html", users=users, page=page, total_pages=total_pages)

@admin_bp.route("/admin/user/<int:id>")
def user_detail_page(id):
    user = get_user_by_id(id)
    return render_template("admin/user_detail.html", user=user)

@admin_bp.route("/admin/delete_user/<int:id>")
def delete_user_page(id):
    delete_user(id)
    return redirect(url_for('admin.users_page'))

@admin_bp.route("/admin/borrowed_books")
def borrowed_books_page():
    borrowed_books = get_all_borrowed_books()
    return render_template("admin/borrowed_books.html", borrowed_books=borrowed_books)
