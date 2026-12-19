from flask import Blueprint
from flask import Flask,jsonify,json,request,render_template
from flask import session
from database import emp,users
from bson import ObjectId
from pymongo.errors import DuplicateKeyError,PyMongoError
from werkzeug.security import generate_password_hash,check_password_hash


auth_bp=Blueprint(
    "auth",__name__
)

@auth_bp.route("/login",methods=["POST","GET"])
def login():
    if request.method=="GET":
        return render_template("/login.html")
    
    
    email=request.form.get("email")
    password=request.form.get("password")
    user=users.find_one({
        "email":email
    })
    
    if not email or not password:
        return jsonify({"error":"Email and password both are required"})
    
    hashed_password=generate_password_hash(password)
    result=check_password_hash(user["password"],password)
    if user and result:
        session["user_id"]=str(user["_id"])
    
        return "Login Successfull"
    return jsonify({"error":"Invalid email or password"})

@auth_bp.route("/logout")
def logout():
    session.pop("user",None)
    return "Logout Successfully"

@auth_bp.route("/register",methods=["GET"])
def register_form():
    return render_template("register.html")

@auth_bp.route("/register",methods=["POST"])
def register():
    name=request.form.get("name")
    email=request.form.get("email")
    password=request.form.get("password")
    hashed_password=generate_password_hash(password)
    
    try:
        users.insert_one({
            "name":name,
            "email":email,
            "password":hashed_password
        })
    except DuplicateKeyError:
        return jsonify({
            "Error":"Email already registered"
        })
    
    return render_template("/login.html")

