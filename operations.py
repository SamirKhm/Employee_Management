from database import emp
from pymongo.errors import PyMongoError,DuplicateKeyError

try:
    def add_emp(name,age,dept,salary,email):
        employee={
            "name":name,
            "age":age,
            "dept":dept,
            "salary":salary,
            "email":email
        }
        
        result = emp.insert_one(employee)
        
        print("Employee added successfully")
        print(f"Employee ID : {result.inserted_id}")
    
    def display_emp():
        all_emp=emp.find()
        for e in all_emp:
            print(e)
            
    def search_emp(email):
        employee=emp.find_one({
            "email":email
        })
        
        if employee:
            print(employee)
        else:
            print("Employee not found")
            
    def update_salary(email,new_sal):
        result=emp.update_one(
            {"email":email},
            {
                "$set":{"salary":new_sal}
            })
        
        if result.matched_count:
            print("Employee salary updated")
        else:
            print("Employee not found")
            
    def delete_emp(email):
        result=emp.delete_one({
            "email":email
        })
        
        if result.deleted_count:
            print("Employee deleted")
        else:
            print("Employee not found")
            
    def validate_emp(name,age,salary,email):
        if not name:
            return False,"name is required"
        if age<18:
            return False,"Age must be at least 18"
        if salary<0:
            return False,"Salary cant be negative"
        if "@" not in email:
            return False,"Invalid email"
        
        return True,"Valid employee"

except DuplicateKeyError:
    print ("Value already exist")
    
except PyMongoError as e:
    print (e)