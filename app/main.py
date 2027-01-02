
from flask import Blueprint, render_template, request, redirect, url_for, flash
from werkzeug.security import generate_password_hash
from app.models import User, Wallet
from app.extensions import db
main = Blueprint("main", __name__)

@main.route("/")
def home():
    return render_template("home.html")

@main.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        if User.query.filter_by(email=email).first():
            flash("Email already registered!", "danger")
            return redirect(url_for("main.signup"))

        new_user = User(
            name=name,
            email=email,
            password_hash=generate_password_hash(password)
        )

        db.session.add(new_user)
        db.session.flush()

        new_wallet = Wallet(user_id=new_user.id)
        db.session.add(new_wallet)

        db.session.commit()

        flash("Signup successful!", "success")
        return redirect(url_for("main.home"))

    return render_template("signup.html")