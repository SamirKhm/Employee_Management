from flask import Blueprint
from flask import Flask,jsonify,json,request,render_template
from flask import session
from database import emp,users
from bson import ObjectId
from pymongo.errors import DuplicateKeyError,PyMongoError
from werkzeug.security import generate_password_hash,check_password_hash

employee_bp=Blueprint("employee",__name__)


def serialize_employee(employee):
    employee["_id"]=str(employee["_id"])
    return employee


@employee_bp.route("/employees",methods=["GET"])
def get_employees():
    try:
        result=emp.find()
        
        employee_list=[
            serialize_employee(employee)
            for employee in result
        ]
        
        
        
        return render_template("employees.html",employee_list=employee_list)
    except PyMongoError:
        return jsonify({
            "error":"Database operation failed"
        }),500
        
@employee_bp.route("/add-employee",methods=["POST","GET"])
def add_employee():
    if request.method=="POST":
        name=request.form.get("name")
        age=int(request.form.get("age"))
        dept=request.form.get("department")
        salary=int(request.form.get("salary"))
        email=request.form.get("email")
        
        try:
            emp.insert_one({
                "name":name,
                "age":age,
                "dept":dept,
                "salary":salary,
                "email":email
            })
            
            return "Employee added successfully"
        except DuplicateKeyError as error:
            return jsonify({
                "error":"Email already exist"
            }),409
            
        except PyMongoError as error:
            return jsonify({
                "error":"Database operation failed"
            }),500
    return render_template("add-employee.html")
        

        
@employee_bp.route("/employees/<employee_id>",methods=["GET"])
def get_employee(employee_id):
    
    if not ObjectId.is_valid(employee_id):
        return jsonify({
            "error":"Invalid Employee ID"
        }),400
        
    employee=emp.find_one({
        "_id":ObjectId(employee_id)
    })
    
    if employee:
        return jsonify(serialize_employee(employee)),200
    return jsonify({"error":"Employee not found"}),400

@employee_bp.route("/employees/<employee_id>",methods=["PATCH"])
def update_employee(employee_id):
    if not ObjectId.is_valid(employee_id):
            return jsonify({
                "error":"Invalid Employee ID"
            }),400
    data=request.get_json(silent=True)
    
    if not isinstance(data,dict):
        return jsonify({"error":"JSON body required"}),400
    
    allowed_fields=["name","department"]
    
    update_data={
        key:value
        for key,value in data.items()
        if key in allowed_fields
    }
    
    if not update_data:
        return jsonify({"error":"No valid fields provided"}),400
    
    try:
        result=emp.update_one({
            "_id":ObjectId(employee_id),
            
        },{"$set":update_data})
        
        if result.matched_count:
            return jsonify({"message":"Employee Updated"}),200
        
        return jsonify({"Error":"Employew not found"}),404
    except PyMongoError:
        return jsonify({
            "error":"Database operation failed"
        }),500
        
@employee_bp.route("/employees/<employee_id>",methods=["DELETE"])
def delete_employee(employee_id):
    if not ObjectId.is_valid(employee_id):
                return jsonify({
                    "error":"Invalid Employee ID"
                }),400
                
    try:
        result=emp.delete_one({
            "_id":ObjectId(employee_id)
        })
        
        if result.deleted_count:
            return jsonify({
                "message":"Employee deleted"
            }),200
            
        return jsonify({"error":"Employee not found"}),404
    
    except PyMongoError:
        return jsonify({
            "error":"Database operation failed"
        }),500
        