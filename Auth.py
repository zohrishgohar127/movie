from sqlalchemy.orm import Session
from database import Add_SignUP,Add_SignIN,Add_Logout
class Simple_SignUP_class:
    def __init__(self,user_name,email,password,Date):
        self.user_name=user_name
        self.email=email
        self.password=password
        self.Date=Date
        
class Simple_SignIN_class:
    def __init__(self,user_name,email,password):
        self.user_name=user_name
        self.email=email
        self.password=password
        
class Simple_Logout_class:
    def __init__(self,signup_id):
        self.signup_id=signup_id
        
class SignUp:
    def add_Signup_Info(self,db:Session,req):
        signup_obj=Simple_SignUP_class(
            user_name=req.user_name,
            email=req.email,
            password=req.password,
            Date=req.Date
        )
        signup=Add_SignUP(
            db=db,
            user_name=signup_obj.user_name,
            email=signup_obj.email,
            password=signup_obj.password,
            Date=signup_obj.Date)
        
        return signup
    
    
    def add_Signin_Info(self,db:Session,req):
        signin_obj=Simple_SignIN_class(
            user_name=req.user_name,
            email=req.email,
            password=req.password
        )
        signin=Add_SignIN(
            db=db,
            user_name=signin_obj.user_name,
            email=signin_obj.email,
            password=signin_obj.password)
        
        return signin  

    def add_Logout_Info(self,db:Session,req):
        logout_obj=Simple_Logout_class(
            signup_id=req.signup_id
        )
        logout=Add_Logout(
            db=db,
            signup_id=logout_obj.signup_id)
        
        return logout 

