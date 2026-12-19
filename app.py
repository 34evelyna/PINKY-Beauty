from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = os.environ.get("PINKY_SECRET_KEY", "local-learning-key-change-before-deployment")
DB_NAME = "pinky.db"

PRODUCTS = [
    {"id": 1, "name": "Face Cream", "price": 5000, "category": "Skincare",
     "image": "images/face-cream.jpg", "description": "A moisturizing face cream for everyday skincare."},
    {"id": 2, "name": "Lip Gloss", "price": 2500, "category": "Makeup",
     "image": "images/lip-gloss.jpg", "description": "A glossy lip finish."},
    {"id": 3, "name": "Body Lotion", "price": 4000, "category": "Body Care",
     "image": "images/body-lotion.jpg", "description": "A body lotion for daily moisturizing."},
]

def db():
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with db() as connection:
        connection.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer TEXT NOT NULL,
            phone TEXT NOT NULL,
            address TEXT NOT NULL,
            items TEXT NOT NULL,
            total INTEGER NOT NULL,
            payment_method TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Received'
        )
        """)
        connection.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            customer TEXT NOT NULL,
            rating INTEGER NOT NULL,
            comment TEXT NOT NULL
        )
        """)

@app.route("/")
def home():
    with db() as connection:
        reviews = connection.execute(
            "SELECT reviews.*, products_dummy.name FROM reviews "
            "LEFT JOIN (SELECT 1 AS id, 'Face Cream' AS name UNION SELECT 2, 'Lip Gloss' UNION SELECT 3, 'Body Lotion') "
            "AS products_dummy ON reviews.product_id = products_dummy.id ORDER BY reviews.id DESC"
        ).fetchall()
    return render_template("index.html", products=PRODUCTS, reviews=reviews)

@app.route("/place-order", methods=["POST"])
def place_order():
    customer = request.form.get("customer", "").strip()
    phone = request.form.get("phone", "").strip()
    address = request.form.get("address", "").strip()
    items = request.form.get("items", "").strip()
    payment_method = request.form.get("payment_method", "Pay on delivery")

    try:
        total = int(request.form.get("total", "0"))
    except ValueError:
        total = 0

    if not customer or not phone or not address or not items or total <= 0:
        flash("Please complete the form and add items to your cart.")
        return redirect(url_for("home"))

    # Learning demo: payment is not collected and cart prices are not verified server-side.
    with db() as connection:
        cursor = connection.execute(
            "INSERT INTO orders(customer, phone, address, items, total, payment_method) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (customer, phone, address, items, total, payment_method)
        )
        order_id = cursor.lastrowid

    return render_template("confirmation.html", order_id=order_id,
                           customer=customer, total=total, payment_method=payment_method)

@app.route("/review", methods=["POST"])
def submit_review():
    customer = request.form.get("customer", "").strip()
    comment = request.form.get("comment", "").strip()
    try:
        product_id = int(request.form.get("product_id", "1"))
        rating = int(request.form.get("rating", "5"))
    except ValueError:
        flash("Choose a valid product and rating.")
        return redirect(url_for("home"))

    if customer and comment and product_id in (1, 2, 3) and 1 <= rating <= 5:
        with db() as connection:
            connection.execute(
                "INSERT INTO reviews(product_id, customer, rating, comment) VALUES (?, ?, ?, ?)",
                (product_id, customer, rating, comment)
            )
    else:
        flash("Please fill in the review form correctly.")
    return redirect(url_for("home"))

def admin_only(route_function):
    @wraps(route_function)
    def wrapped(*args, **kwargs):
        if not session.get("admin_logged_in"):
            return redirect(url_for("admin_login"))
        return route_function(*args, **kwargs)
    return wrapped

@app.route("/admin", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        # For local learning only. Set PINKY_ADMIN_PASSWORD to a private password.
        expected = os.environ.get("PINKY_ADMIN_PASSWORD", "change-me")
        if request.form.get("password") == expected:
            session["admin_logged_in"] = True
            return redirect(url_for("admin_dashboard"))
        flash("Password is incorrect.")
    return render_template("admin_login.html")

@app.route("/dashboard")
@admin_only
def admin_dashboard():
    with db() as connection:
        orders = connection.execute("SELECT * FROM orders ORDER BY id DESC").fetchall()
    return render_template("admin.html", orders=orders)

@app.route("/admin/logout")
def admin_logout():
    session.clear()
    return redirect(url_for("admin_login"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
