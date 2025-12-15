
from fastapi import FastAPI, HTTPException,Depends
from pydantic import BaseModel,EmailStr,model_validator
import random
from typing import List,Optional
from datetime import date
from database import SessionLocal
from sqlalchemy.orm import Session
from Movie import Movieclass
from Actors import ActorClass
from Nationality import NationalityClass
from ProductionHouse import ProductionHouseClass
from Auth import SignUp
from datetime import date
from typing_extensions import Self
from database import get_db,get_movie,get_movie_byID,get_actors_above_50,get_All_Actor,get_All_Actor_ofMovieID,get_Actor_byID,get_Actors_fromUSA,update_ActorName,get_All_Nationalities,get_Nationality_byID,add_Movie,add_Actors,Add_Nationality
# from file_handler import add_m_tconnections , update_actors_in_file

app = FastAPI(
    title="Movie Ticket Booking API",
    description="A simple API to manage movie tickets using CRUD operations.",
    version="1.0"
)
movie_obj=Movieclass()
actor_obj=ActorClass()
nationality_obj=NationalityClass()
productionHouse_obj=ProductionHouseClass()
signUp_object=SignUp()

class MovieRequest(BaseModel):
    title:Optional[str]=None
    total_seats:Optional[int]=None
    movie_revenue:Optional[int]=None
    oscar_nominated:Optional[bool]=None
    production_id:Optional[int]=None
    release_year:Optional[date]=None
    actor_id:List[int]

class MovieResponse(BaseModel):
    title:Optional[str]=None
    total_seats:Optional[int]=None
    movie_revenue:Optional[int]=None
    oscar_nominated:Optional[bool]=None
    production_id:Optional[int]=None
    release_year:Optional[date]=None
    actor_id:List[int]=[]
    
class MovieResponseWithoutActorID(BaseModel):
    title:Optional[str]=None
    total_seats:Optional[int]=None
    movie_revenue:Optional[int]=None
    oscar_nominated:Optional[bool]=None
    production_id:Optional[int]=None
    release_year:Optional[date]=None
    


# class UpdateMovieRequest(BaseModel):
#     title: Optional[str] = None
#     total_seats: Optional[int] = None
#     movie_revenue: Optional[int] = None
#     oscar_nominated: Optional[bool] = None
#     production_house: Optional[str] = None
#     actors: Optional[List[str]] = None
#     replace_actor: Optional[str] = None  
#     new_actor: Optional[str] = None 
#     release_year: Optional[int] = None
    
class ActorRequest(BaseModel):
    name:str
    age:int
    gender:str
    nationality_id:int
   
    
class ActorResponse(BaseModel):
    name:str
    age:int
    gender:str
    nationality_id:Optional[int]=None
    
class NationalityRequest(BaseModel):
    country_name:str
    continent:str
    hemisphere:str
    
class NationalityResponse(BaseModel):
    country_name:str
    continent:str
    hemisphere:str

class ProductionRequest(BaseModel):
    name:str
    detail:str
    country:str
    founded_year:int 

class ProductionResponse(BaseModel):
    name:str
    detail:str
    country:str
    founded_year:int 
    
class SignUPRequest(BaseModel):
    user_name:str
    email:EmailStr
    password:str
    Date:date
    
class SignUPResponse(BaseModel):
    user_name:str
    email:EmailStr
    password:str
    Date:date 
    
class SignUPResponseAdd(BaseModel):
    message: str
    user_name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    Date: Optional[date] = None
    
class SignINRequest(BaseModel):
    user_name: Optional[str] = None
    email: Optional[EmailStr] = None
    password:str
    
    @model_validator(mode="after")
    def check_username_or_email(self)->Self:
        user_name=self.user_name
        email=self.email
        if not user_name and not email:
            raise ValueError("either username and email must provided")
        return self
    

class SignINResponse(BaseModel):
    message:str
    
class LogoutRequest(BaseModel):
    signup_id:int
class LogoutResponse(BaseModel):
    message:str
      
# class UpdateActor(BaseModel):
#     new_actor:str
#     old_actor:str
    
# class UpdateMultipleActor(BaseModel):
#     multiple_actors:List[UpdateActor]

# class AddActorsRequest(BaseModel):
#     actors: List[str] 
    
class updateActorRequest(BaseModel):
    new_actor:str

# def get_db():
#     db=SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# for single actor
# @app.post("/add_movies",response_model=MovieResponse)
# def add_movies(req:MovieRequest, db:Session=Depends(get_db)):
#     movie= models.Movie(moviepk=req.moviepk,title=req.title,total_seats=req.total_seats,movie_revenue=req.movie_revenue,
#                          oscar_nominated=req.oscar_nominated,production_house=req.production_house,
#                          release_year=req.release_year,actor_id=req.actor_id)
#     db.add(movie)
#     db.commit()
#     db.refresh(movie)
#     return movie





# for multiple actors

# @app.post("/add_movies",response_model=MovieResponse)
# def add_movies(req:MovieRequest, db:Session=Depends(get_db)):
#     movie= models.Movie(title=req.title,total_seats=req.total_seats,movie_revenue=req.movie_revenue,
#                          oscar_nominated=req.oscar_nominated,production_house=req.production_house,
#                          release_year=req.release_year)
#     all_actors = db.query(models.Actor).filter(models.Actor.actor_id.in_(req.actor_id)).all()
#     # all_actors = db.query(models.Actor).filter(models.Actor.actor_id == req.actor_id).all()

#     if not all_actors:
#         raise HTTPException(status_code=404,detail="no such actor id exixt")
    
#     movie.actors = all_actors
#     db.add(movie)
#     db.commit()
#     db.refresh(movie)
#     # return movie
    
#     actor_ids=[]
#     for actor in movie.actors:
#         actor_ids.append(actor.actor_id)
        
        
#     return MovieResponse(
#         title=movie.title,
#         total_seats=movie.total_seats,
#         movie_revenue=movie.movie_revenue,
#         oscar_nominated=movie.oscar_nominated,
#         production_house=movie.production_house,
#         release_year=movie.release_year,
#         actor_id=actor_ids
#     )

@app.post("/SignUP",response_model=SignUPResponseAdd)
def SignUp(req:SignUPRequest,db:Session=Depends(get_db)):
    return signUp_object.add_Signup_Info(db,req)

@app.post("/SignIN",response_model=SignINResponse)
def SignIn(req:SignINRequest,db:Session=Depends(get_db)):
    return signUp_object.add_Signin_Info(db,req)

@app.post("/Logout",response_model=LogoutResponse)
def Logout(req:LogoutRequest,db:Session=Depends(get_db)):
    return signUp_object.add_Logout_Info(db,req)
    

@app.post("/add_movies",response_model=MovieResponse)
def add_movies(req:MovieRequest, db:Session=Depends(get_db)):
    return movie_obj.add_movie_func(db, req)


# @app.get("/get_all_movies",response_model=List[MovieResponse])
# def get_all_movies(db:Session=Depends(get_db)):
#     movies=db.query(models.Movie).all()
#     return movies


# @app.get("/get_all_movies", response_model=List[MovieResponse])
# def get_all_movies(db: Session = Depends(get_db)):
#     movies = db.query(models.Movie).all()
#     result = []
#     for movie in movies:
#         actor_ids=[]
#         for actor in movie.actors:
#             actor_ids.append(actor.actor_id)
#         result.append(
#             MovieResponse(
#                 title=movie.title,
#                 total_seats=movie.total_seats,
#                 movie_revenue=movie.movie_revenue,
#                 oscar_nominated=movie.oscar_nominated,
#                 production_house=movie.production_house,
#                 release_year=movie.release_year,
#                 actor_id=actor_ids
#             )
#         )
#     return result

@app.get("/get_all_movies", response_model=List[MovieResponse])
def get_all_movies(db:Session=Depends(get_db)):
    return movie_obj.get_Allmovie_func(db)

# # @app.get("/get_movie_by-id",response_model=MovieResponse)
# # def get_movie_by_id(movie_id:int,db:Session=Depends(get_db)):
# #     movie_byID=db.query(models.Movie).filter(models.Movie.movie_id==movie_id).first()
# #     if not movie_byID:
# #         raise HTTPException(status_code=404, detail="no such movie ID found")
# #     return movie_byID

@app.get("/get_movies_actorAge40_nationalityUSA",response_model=List[MovieResponseWithoutActorID])
def movies_actorAge40_nationalityUSA(db:Session=Depends(get_db)):
    return movie_obj.movies_havingActore40_nationalityUSA(db)
    
    

@app.get("/get_movie_by-id", response_model=MovieResponse)
def get_movie_by_id(movie_id: int, db: Session = Depends(get_db)):
    return movie_obj.get_movie_BYID_func(db,movie_id)
    
@app.get("/get_actor_above50",response_model=List[ActorResponse])
def get_ActorByMovieID_Above50(movie_id:int,db:Session=Depends(get_db)):
    return actor_obj.get_Actor_Above50_func(db,movie_id) 


@app.post("/add_actors", response_model=ActorResponse)
def add_actor(req:ActorRequest,db:Session=Depends(get_db)):
    return actor_obj.add_actor_func(db,req)
    
@app.get("/get_all_actors", response_model=List[ActorResponse])
def get_all_actors(db:Session=Depends(get_db)):
    return actor_obj.get_All_Actors_func(db)

@app.get("/get_all_actor_ofmovieID")
def get_all_actor_ofmovieID(movie_id: int, db: Session = Depends(get_db)):
    return actor_obj.get_ALLactor_OfMovieID_func(db,movie_id)


@app.get("/get_actor_by-id",response_model=ActorResponse)
def get_by_id(actor_id:int,db:Session=Depends(get_db)):
    return actor_obj.get_ALL_ActorByID_func(db,actor_id)


@app.get("/get_actors_from_USA",response_model=List[ActorResponse])
def get_actors_from_USA(db:Session=Depends(get_db)):
    return actor_obj.get_Actor_FromUSA_func(db)

@app.put("/update_actor_name",response_model=ActorResponse)
def update_actor_name(actor_id:int,req:updateActorRequest,db:Session=Depends(get_db)):
    return actor_obj.Update_ActorName_func(db,actor_id,req)




@app.post("/add_nationality",response_model=NationalityResponse)
def add_nationality(req:NationalityRequest,db:Session=Depends(get_db)):
    return nationality_obj.add_nationality(db,req)

@app.get("/get_all_nationalities",response_model=List[NationalityResponse])
def get_all_nationalities(db:Session=Depends(get_db)):
    return nationality_obj.get_AllNationality_func(db)

@app.get("/get_nationality_by_id",response_model=NationalityResponse)
def get_nationality_by_id(nationality_id:int ,db:Session=Depends(get_db)):
    return nationality_obj.get_NationalityByID_func(db,nationality_id)
    
@app.post("/add_production_house",response_model=ProductionResponse)
def add_productionHouse(req:ProductionRequest,db:Session=Depends(get_db)):
    return productionHouse_obj.add_productionHouse_func(db,req)
    
@app.get("/get_all_productionHouses",response_model=List[ProductionResponse])
def get_all_productionHouses(db:Session=Depends(get_db)):
    return productionHouse_obj.get_All_productionHouse_func(db)

@app.get("/get_productonHouse_byID",response_model=ProductionResponse)
def get_productonHouse_byID(production_id:int,db:Session=Depends(get_db)):
    return productionHouse_obj.get_ProductionHouse_byID(db,production_id)

@app.get("/search_productionHouse_byDetail",response_model=List[ProductionResponse])
def search_productionHouse_byDetail(detail:str,db:Session=Depends(get_db)):
    return productionHouse_obj.search_productionHouses_byDetail(db,detail)
    
# # class Movie:
# #     def __init__(self,title: Optional[str] = None,total_seats: Optional[int] = None,movie_revenue: Optional[int] = None,oscar_nominated: Optional[bool] = None,
# #         production_house: Optional[str] = None,actors: Optional[List[str]] = None,release_year: Optional[int] = None):         
# #          self.title=title
# #          self.total_seats=total_seats
# #          self.movie_revenue=movie_revenue
# #          self.oscar_nominated=oscar_nominated
# #          self.production_house=production_house
# #          self.actors=actors
# #          self.release_year=release_year

# # movies = {}

# # @app.post("/add-movie")
# # def add_movie(request: add_Movie_request):

# #     try:
# #          movie_id = random.randint(1, 10)
# #          while movie_id in movies:
# #               movie_id = random.randint(1, 10)
# #          movie_obj = Movie(title=request.title,total_seats=request.total_seats,movie_revenue=request.movie_revenue,
# #              oscar_nominated=request.oscar_nominated,production_house=request.production_house,actors=request.actors,release_year=request.release_year)
# #          movies[movie_id] = movie_obj
# #         #  add=add_m_to_file(movie_id,movie_obj)
# #         #  print("add file",add)
# #         #  print("adding file",add_m_to_file)
            
# #          return {"message": "Movie added successfully", "movie": movies[movie_id]}
             
    
# #     except Exception:
# #         return{"error": "Something went wrong"}

# # @app.post("/add_actors")
# # def post_actors(movie_id: int, request: AddActorsRequest):
# #     if movie_id not in movies:
# #         raise HTTPException(status_code=404, detail="Movie ID not found")
    
# #     movie_obj = movies[movie_id]
    
# #     for actor in request.actors:
# #         if actor not in movie_obj.actors:
# #             movie_obj.actors.append(actor)
    
# #     # add_m_to_file(movie_id, movie_obj)
    
# #     return {
# #         "message": "Actors added successfully",
# #         "actors": movie_obj.actors
# #     }


# #     #     movies[movie_id] = {"title": request.title, "total_seats": request.total_seats, 
# #     #                          "revenue":request.movie_revenue,"oscar_nominated":request.oscar_nominated,
# #     #                          "production_house":request.production_house,"actors":request.actors,
# #     #                          "release_year":request.release_year,"counter":0}
# #     #     return {"message": "Movie added successfully", "movie": movies[request.movie_id]}
# #     # except Exception:
# #     #     return{"error": "Something went wrong"}

# # @app.get("/movies")
# # def get_all_movies():
# #     try:
# #         return movies
# #     except Exception:
# #         return{"error": "Something went wrong"}
    
# # @app.put("/update_actors")
# # def update_actors(movie_id: int, update_actor: UpdateMultipleActor):
# #     if movie_id not in movies:
# #         raise HTTPException(status_code=404, detail="Movie ID not found")
    
# #     movie_obj = movies[movie_id]
# #     if not movie_obj.actors:
# #         raise HTTPException(status_code=400, detail="No actors found in this movie")
    
# #     updated_list = []

# #     for a in update_actor.multiple_actors:
# #         old_actor = a.old_actor
# #         new_actor = a.new_actor
# #         if old_actor in movie_obj.actors:
# #             index = movie_obj.actors.index(old_actor)
# #             movie_obj.actors[index] = new_actor
# #             updated_list.append({"old_actor": old_actor, "new_actor": new_actor})
# #         else:
# #             updated_list.append({"old_actor": old_actor, "new_actor": None})
    
# #     # update_actors_in_file(movie_id, movie_obj.actors)

    
# #     # add_m_to_file(movie_id, movie_obj)
    
# #     return {
# #         "message": "Actors updated successfully",
# #         "updated_actors": updated_list,
# #         "current_actors": movie_obj.actors
# #     }
   
        
    
    
# # # @app.get("/get_movie_by_id/{movie_id}")
# # # def get_movie_by_id(movie_id: int):
# # #     try:
# # #         if movie_id not in movies:
# # #             raise HTTPException(status_code=404, detail="Movie ID not found")
# # #         return movies[movie_id]
# # #     except Exception:
# # #         return {"error": "Something went wrong"}
    



# # # @app.put("/update_actor/{movie_id}")
# # # def update_actor(movie_id: int, update: UpdateMovieRequest):
# # #     if movie_id not in movies:
# # #         raise HTTPException(status_code=404, detail="Movie ID not found")
# # #     m=movies[movie_id]
# # #     if m.actors is None:
# # #         raise HTTPException(status_code=400, detail="No actors list found")
# # #     if update.replace_actor and update.new_actor:
# # #         if update.replace_actor in m.actors:
# # #              ind=m.actors.index(update.replace_actor)
# # #              m.actors[ind]=update.new_actor
# # #         else:
# # #             raise HTTPException(status_code=404, detail="Actor not found")
# # #     # print(m.__dict__)
# # #     print(vars(m))
# # #     return{"message":"actor updated successfully", "movie":vars(m)}



# # # @app.put("/update/{movie_id}")
# # # def update_all(movie_id: int, update: UpdateMovieRequest):
# # #     if movie_id not in movies:
# # #         raise HTTPException(status_code=404, detail="Movie ID not found")
# # #     m=movies[movie_id]
# # #     print("printing m")
# # #     print("title printing")
# # #     print(m.title)
# # #     print("printing total seats")
# # #     print(m.total_seats)
# # #     print("printing revenue")
# # #     print(m.movie_revenue)
    

# # #     if update.title is not None:
# # #         m.title= update.title
# # #     if update.total_seats is not None:
# # #         m.total_seats = update.total_seats
# # #     if update.movie_revenue is not None:
# # #         m.movie_revenue = update.movie_revenue
# # #     if update.oscar_nominated is not None:
# # #         m.oscar_nominated = update.oscar_nominated
# # #     if update.production_house is not None:
# # #         m.production_house = update.production_house
# # #     if update.actors is not None:
# # #         m.actors = update.actors
# # #     if m.actors is not None:
# # #         list_of_actors=m.actors
# # #         if update.replace_actor and update.new_actor:
# # #             if update.replace_actor in m.actors:
# # #                 index = m.actors.index(update.replace_actor)
# # #                 m.actors[index] = update.new_actor
# # #             else:
# # #                 print("Actor not found")      
# # #         m.actors=list_of_actors

# # #     print(type(m))
# # #     print(m)
# # #     return {"message":"Movie updated successfully", "movie": m}

   



# # # @app.put("/update-revenue/{movie_id}")
# # # def update_movie_revenue(movie_id:int,movie_revenue:Optional[str]=None):
# # #     if movie_id not in movies:
# # #         raise HTTPException(status_code=404,detail="Movie ID not found")
# # #     if movie_revenue is not None:
# # #         movies[movie_id]["movie_revenue"]=movie_revenue
# # #     return{"message":"Movie updated successfully", "movie":movies[movie_id]}

# # # @app.put("/update-oscar_nominated/{movies_id}")
# # # def update_oscar_nominated(movie_id:int,oscar_nominated:Optional[bool]=None):
# # #     if movie_id not in movies:
# # #         raise HTTPException(status_code=404,detail="Movie ID not found")
# # #     if oscar_nominated is not None:
# # #         movies[movie_id]["oscar_nominated"]=oscar_nominated
# # #     return{"message":"Movie updated successfully", "movie":movies[movie_id]}


# # # @app.put("/update-production_house/{movies_id}")
# # # def update_production_house(movie_id:int,production_house:Optional[str]=None):
# # #     if movie_id not in movies:
# # #         raise HTTPException(status_code=404,detail="Movie ID not found")
# # #     if production_house is not None:
# # #         movies[movie_id]["production_house"]=production_house
# # #     return{"message":"Movie updated successfully", "movie":movies[movie_id]}


# # # @app.put("/update-release_year/{movies_id}")
# # # def update_release_year(movie_id:int,release_year:date):
# # #     if movie_id not in movies:
# # #         raise HTTPException(status_code=404,detail="Movie ID not found")
# # #     if release_year is not None:
# # #         movies[movie_id]["release_year"]=release_year
# # #     return{"message":"Movie updated successfully", "movie":movies[movie_id]}


# # # @app.put("/update-actors/{movies_id}")
# # # def update_actors(movie_id:int,actors:Optional[str]=None):
# # #     if movie_id not in movies:
# # #         raise HTTPException(status_code=404,detail="Movie ID not found")
# # #     if actors is not None:
# # #         movies[movie_id]["actors"]=actors
# # #     return{"message":"Movie updated successfully", "movie":movies[movie_id]}

# # # @app.delete("/delete-movie/{movie_id}")
# # # def delete_movie(movie_id: int):
# # #     try:
# # #         if movie_id not in movies:
# # #             raise HTTPException(status_code=404, detail="Movie not found")
# # #         del movies[movie_id]
# # #         return {"message": "Movie deleted successfully"}
# # #     except Exception:
# # #         return{"error": "Something went wrong"}'