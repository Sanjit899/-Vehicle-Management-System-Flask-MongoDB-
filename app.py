from flask import Flask, render_template, request, redirect, url_for, session
from pymongo import MongoClient
from bson.objectid import ObjectId
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.secret_key = "super-secret-key-change-this"

# -----------------------------
# MongoDB Configuration
# -----------------------------
client = MongoClient("mongodb://localhost:27017/")
db = client["vehicle_management"]

vehicles_collection = db["vehicles"]
users_collection = db["users"]

# -----------------------------
# AUTH DECORATORS
# -----------------------------
def login_required():
    if "user_id" not in session:
        return False
    return True

def admin_required():
    return session.get("role") == "admin"

# -----------------------------
# REGISTER
# -----------------------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        user = {
            "username": request.form["username"],
            "password": generate_password_hash(request.form["password"]),
            "role": request.form["role"]  # admin or user
        }
        users_collection.insert_one(user)
        return redirect(url_for("login"))
    return render_template("register.html")

# -----------------------------
# LOGIN
# -----------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = users_collection.find_one({"username": request.form["username"]})
        if user and check_password_hash(user["password"], request.form["password"]):
            session["user_id"] = str(user["_id"])
            session["role"] = user["role"]
            return redirect(url_for("index"))
    return render_template("login.html")

# -----------------------------
# LOGOUT
# -----------------------------
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# -----------------------------
# HOME
# -----------------------------
@app.route("/")
def index():
    if not login_required():
        return redirect(url_for("login"))

    vehicles = vehicles_collection.find()
    return render_template("index.html", vehicles=vehicles, role=session["role"])

# -----------------------------
# ADD VEHICLE (ADMIN ONLY)
# -----------------------------
@app.route("/add", methods=["GET", "POST"])
def add_vehicle():
    if not login_required() or not admin_required():
        return redirect(url_for("index"))

    if request.method == "POST":
        image = request.files.get("image")

        image_filename = None
        if image and image.filename != "":
            image_filename = secure_filename(image.filename)
            image.save(os.path.join(app.config["UPLOAD_FOLDER"], image_filename))

        vehicles_collection.insert_one({
            "vehicle_number": request.form["vehicle_number"],
            "owner_name": request.form["owner_name"],
            "vehicle_type": request.form["vehicle_type"],
            "model": request.form["model"],
            "year": request.form["year"],
            "image": image_filename
        })

        return redirect(url_for("index"))

    return render_template("add_vehicle.html")


# -----------------------------
# EDIT VEHICLE (ADMIN ONLY)
# -----------------------------
@app.route("/edit/<id>", methods=["GET", "POST"])
def edit_vehicle(id):
    if not login_required() or not admin_required():
        return redirect(url_for("index"))

    vehicle = vehicles_collection.find_one({"_id": ObjectId(id)})

    if request.method == "POST":
        vehicles_collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": request.form}
        )
        return redirect(url_for("index"))

    return render_template("edit_vehicle.html", vehicle=vehicle)

# -----------------------------
# DELETE VEHICLE (ADMIN ONLY)
# -----------------------------
@app.route("/delete/<id>")
def delete_vehicle(id):
    if not login_required() or not admin_required():
        return redirect(url_for("index"))

    vehicles_collection.delete_one({"_id": ObjectId(id)})
    return redirect(url_for("index"))

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if "user_id" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        db.contacts.insert_one({
            "name": request.form["name"],
            "email": request.form["email"],
            "message": request.form["message"]
        })
        return render_template("contact.html", success=True)

    return render_template("contact.html")

@app.route("/payment")
def payment():
    if "user_id" not in session:
        return redirect(url_for("login"))

    user = users_collection.find_one(
        {"_id": ObjectId(session["user_id"])}
    )

    current_plan = user.get("plan", "basic")

    return render_template(
        "payment.html",
        current_plan=current_plan
    )


@app.route("/demo-payment-success", methods=["POST"])
def demo_payment_success():
    if "user_id" not in session:
        return redirect(url_for("login"))

    # Upgrade user to Pro (demo)
    users_collection.update_one(
        {"_id": ObjectId(session["user_id"])},
        {"$set": {"plan": "pro"}}
    )

    return redirect(url_for("payment"))



@app.route("/admin-dashboard")
def admin_dashboard():
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("login"))

    total_users = users_collection.count_documents({})
    total_vehicles = vehicles_collection.count_documents({})
    total_messages = db.contacts.count_documents({})

    return render_template(
        "admin_dashboard.html",
        total_users=total_users,
        total_vehicles=total_vehicles,
        total_messages=total_messages
    )

@app.route("/contact-messages")
def contact_messages():
    if "user_id" not in session or session.get("role") != "admin":
        return redirect(url_for("login"))

    messages = list(db.contacts.find())

    return render_template(
        "contact.html",
        messages=messages
    )

UPLOAD_FOLDER = "static/images"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# -----------------------------
# RUN
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
