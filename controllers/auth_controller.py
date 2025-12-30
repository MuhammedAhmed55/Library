from flask import Blueprint, render_template, request, redirect, session
from models.user_model import create_user, get_user_by_email
import bcrypt

auth_bp = Blueprint('auth', __name__)

@auth_bp.route("/")
def landing():
    return render_template("landing/index.html")

@auth_bp.route("/signup", methods=["GET","POST"])
def signup():
    if request.method=="POST":
        create_user(
            request.form['name'],
            request.form['email'],
            request.form['password']
        )
        return redirect("/login")
    return render_template("auth/signup.html")

@auth_bp.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        user = get_user_by_email(request.form['email'])
        if user and bcrypt.checkpw(request.form['password'].encode(), user['password'].encode()):
            session['user_id'] = user['id']
            session['role'] = user['role']
            if user['role'] == 'admin':
                return redirect("/admin/dashboard")
            else:
                return redirect("/user/dashboard")
        else:
            return "Invalid credentials"
    return render_template("auth/login.html")

@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect("/")
