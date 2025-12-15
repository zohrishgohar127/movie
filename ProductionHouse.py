from database import Add_ProductionHouse,get_All_ProductionHouse,get_ProductionHouses_byID,search_productionHouse
from sqlalchemy.orm import Session
from fastapi import HTTPException

class Simple_ProductionHouse_Class:
    def __init__(self,name,detail,country,founded_year):
        self.name=name
        self.detail=detail
        self.country=country
        self.founded_year=founded_year
        
class ProductionHouseClass:
    def add_productionHouse_func(self,db:Session,req):
        
        productionHouse_obj=Simple_ProductionHouse_Class(name=req.name,detail=req.detail,country=req.country,founded_year=req.founded_year)
        production_house=Add_ProductionHouse(db=db,name=productionHouse_obj.name,detail=productionHouse_obj.detail,country=productionHouse_obj.country,founded_year=productionHouse_obj.founded_year)
        
        return production_house
    
    def get_All_productionHouse_func(self,db:Session):
        production_house=get_All_ProductionHouse(db)
        return production_house
    
    def get_ProductionHouse_byID(self,db:Session,production_id:int):
        get_production_ByID=get_ProductionHouses_byID(db,production_id)
        if not get_production_ByID:
            raise HTTPException(status_code=404, detail="no such production ID found")
        return get_production_ByID
    
    def search_productionHouses_byDetail(seld,db:Session,detail:str):
        search=search_productionHouse(db,detail)
        return search
    
    