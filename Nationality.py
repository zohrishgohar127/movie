from database import Add_Nationality,get_All_Nationalities,get_Nationality_byID
from sqlalchemy.orm import Session
from fastapi import HTTPException

class Simple_Nationality_Class:
    def __init__(self,counrty_name,continent,hemisphere):
        self.counrty_name=counrty_name
        self.continent=continent
        self.hemisphere=hemisphere
        
class NationalityClass:
    def add_nationality(self,db:Session,req):
        nationality_object=Simple_Nationality_Class(
            counrty_name=req.country_name,
            continent=req.continent,
            hemisphere=req.hemisphere
        )
        
        nationality=Add_Nationality(
            db=db,
            country_name=nationality_object.counrty_name,
            continent=nationality_object.continent,
            hemisphere=nationality_object.hemisphere
        )
        
        return nationality
    
    def get_AllNationality_func(self,db:Session):
        nationalities= get_All_Nationalities(db)
        return nationalities
    
    def get_NationalityByID_func(self,db:Session,nationality_id:int):
        nationality_byID= get_Nationality_byID(db, nationality_id)
        if not nationality_byID:
            raise HTTPException(status_code=404, detail="no such nationality id found")
        return nationality_byID