from sqlalchemy import create_engine,select
from sqlalchemy.orm import sessionmaker,Session
from models import Movie,Actor,Nationality
from fastapi import HTTPException
from typing import List
from datetime import date

DATABASE_URL = "postgresql+psycopg://postgres:zohrish@localhost:5432/moviedatabase"

engine=create_engine(DATABASE_URL)
SessionLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

from models import Base
Base.metadata.create_all(bind=engine)

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

def add_Movie(*,db:Session,title:str,total_seats:int,movie_revenue:int,oscar_nominated:bool,production_house:str,release_year: date, actor_id: List[int]): 
    actors= db.query(Actor).filter(Actor.actor_id.in_(actor_id)).all() 
    if not actors:
        raise HTTPException(status_code=404,detail="no such actor id exixt")
    
    movie=Movie(title=title, total_seats=total_seats, movie_revenue=movie_revenue,oscar_nominated=oscar_nominated,production_house=production_house,release_year=release_year)
    
    movie.actors = actors
    db.add(movie)
    db.commit()
    db.refresh(movie)
    
    actor_ids=[]
    for actor in movie.actors:
        actor_ids.append(actor.actor_id)
    
    return {
        "title": movie.title,
        "total_seats": movie.total_seats,
        "movie_revenue": movie.movie_revenue,
        "oscar_nominated": movie.oscar_nominated,
        "production_house": movie.production_house,
        "release_year": movie.release_year,
        "actor_id": actor_ids
    }

def get_movie(db:Session):
    return db.query(Movie).all()

def get_movie_byID(db:Session,movie_id:int):
    return db.query(Movie).filter(Movie.movie_id == movie_id).first()

def get_actors_above_50(db:Session,movie_id:int):
    return db.query(Actor).join(Movie.actors).filter(Movie.movie_id==movie_id,Actor.age>50).all()

def add_Actors(db:Session,name=str,age=int ,gender=str,nationality_id=int):
    actors=Actor(name=name,age=age ,gender=gender,nationality_id=nationality_id)
    db.add(actors)
    db.commit()
    db.refresh(actors)
    return{
        "name":actors.name,
        "age": actors.age,
        "gender":actors.gender,
        "nationality_id":actors.nationality_id
    }

def get_movieActorNatonality(db:Session):
    return db.query(Movie).join(Movie.actors).join(Actor.nationality).filter(Actor.age>65).filter(Nationality.country_name.ilike("USA")).all() 
    

def get_All_Actor(db:Session):
    return db.query(Actor).all()

def get_All_Actor_ofMovieID(db:Session,movie_id:int):
    return db.query(Movie).filter(Movie.movie_id == movie_id).first()

def get_Actor_byID(db:Session,actor_id:int):
    return db.query(Actor).filter(Actor.actor_id==actor_id).first()

def get_Actors_fromUSA(db:Session):
    return db.query(Actor).join(Nationality).filter(Nationality.country_name.ilike("USA")).all()

def update_ActorName(db:Session,actor_id:int):
    return db.query(Actor).filter(Actor.actor_id==actor_id).first()



def Add_Nationality(db:Session,country_name=str,continent=str,hemisphere=str):
        nationality=Nationality(country_name=country_name,continent=continent,hemisphere=hemisphere)
        db.add(nationality)
        db.commit()
        db.refresh(nationality)
        return {
            "country_name": nationality.country_name,
            "continent":nationality.continent,
            "hemisphere": nationality.hemisphere
        }


def get_All_Nationalities(db:Session):
    return db.query(Nationality).all()

def get_Nationality_byID(db,nationality_id:int):
    return db.query(Nationality).filter(Nationality.nationality_id==nationality_id).first()