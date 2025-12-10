from database import add_Actors,get_All_Actor_ofMovieID,get_All_Actor,get_Actor_byID,get_Actors_fromUSA,update_ActorName,get_actors_above_50
from sqlalchemy.orm import Session
from fastapi import HTTPException

class Simple_Actors_Class:
    def __init__(self,name,age ,gender,nationality_id):
        self.name=name
        self.age=age
        self.gender=gender
        self.nationality_id=nationality_id
        
class ActorClass:
    def add_actor_func(self,db:Session,req):
        actors_object = Simple_Actors_Class(
            name=req.name,
            age=req.age,
            gender=req.gender,
            nationality_id=req.nationality_id
        )
        
        actorss= add_Actors(
            db=db,
            name=actors_object.name,
            age=actors_object.age,
            gender=actors_object.gender,
            nationality_id=actors_object.nationality_id
            )
        return actorss
    
    def get_All_Actors_func(self, db:Session):
        actors=get_All_Actor(db)
        return actors
    
    def get_ALLactor_OfMovieID_func(self,db:Session,movie_id:int):
        movie = get_All_Actor_ofMovieID(db, movie_id)
        if not movie:
            raise HTTPException(status_code=404, detail="movie id does not exist")
    
        actor_names=[]
        for actor in movie.actors:
            actor_names.append(actor.name)
        if not actor_names:
            return {"message": "No actors in this movie"}

        return actor_names
    
    def get_ALL_ActorByID_func(self, db:Session,actor_id:int):
        actor_byID= get_Actor_byID(db,actor_id)
        if not actor_byID:
            raise HTTPException(status_code=404,detail="not found")
        return actor_byID
    
    def get_Actor_FromUSA_func(self, db:Session):
        USA_actors=get_Actors_fromUSA(db)
        if not USA_actors:
            raise HTTPException(status_code=404, detail="no actor found that belong to USA")
        return USA_actors
    
    def Update_ActorName_func(self,db:Session,actor_id:int,req):
        update_name= update_ActorName(db,actor_id)
        if not update_name:
            raise HTTPException(status_code=404, detail="Actor not found")
        update_name.name=req.new_actor
        db.commit()
        return update_name
    
    def get_Actor_Above50_func(self,db:Session,movie_id:int):
        actor_Above50= get_actors_above_50(db,movie_id)
        if not actor_Above50:
            raise HTTPException(status_code=404,detail="no actor found above 50")
        return actor_Above50