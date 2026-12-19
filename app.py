from flask import Flask,jsonify,json,request,render_template
from flask import session
from database import emp,users
from bson import ObjectId
from pymongo.errors import DuplicateKeyError,PyMongoError
from werkzeug.security import generate_password_hash,check_password_hash
import os
from dotenv import load_dotenv
from routes.auth_routes import auth_bp
from routes.employee_routes import employee_bp
load_dotenv()
app=Flask(__name__)

app.secret_key=os.getenv("SECRET_KEY")

app.register_blueprint(employee_bp)
app.register_blueprint(auth_bp)

@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return f"Welcome {session['user']}"
    return "Please login first"

@app.route("/profile")
def profile():
    name="samir"
    return render_template("profile.html",name=name)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about")
def about():
    return "About page"

@app.route("/contact")
def contact():
    return "Contact page"



if __name__=="__main__":
    app.run(debug=True)