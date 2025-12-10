
from sqlalchemy.orm import declarative_base,relationship
from sqlalchemy import Column,Integer,String,Date,JSON,Boolean,Table,ForeignKey
Base=declarative_base()

movie_actor=Table("movie_actor",Base.metadata,Column("movie_id",Integer,ForeignKey("movies.movie_id"),primary_key=True),
                  Column("actor_id",Integer,ForeignKey("actors.actor_id"),primary_key=True))

class Nationality(Base):
    __tablename__="nationality"
    nationality_id=Column(Integer,primary_key=True)
    country_name=Column(String,nullable=False)
    continent=Column(String,nullable=False)
    hemisphere=Column(String,nullable=False)
    
    actor=relationship("Actor",back_populates="nationality")

class Actor(Base):
    __tablename__="actors"
    actor_id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False)
    age=Column(Integer,nullable=False)
    gender=Column(String,nullable=False)
    # nationality=Column(String,nullable=False)
    nationality_id=Column(Integer,ForeignKey("nationality.nationality_id"))
    
    nationality=relationship("Nationality",back_populates="actor")
    # movies=relationship("Movie",back_populates="actors")
    movies=relationship("Movie",secondary=movie_actor,back_populates="actors")

class Movie(Base):
    __tablename__="movies"
    
    movie_id=Column(Integer,primary_key=True)
    title=Column(String,nullable=False)
    total_seats=Column(Integer,nullable=False)
    movie_revenue=Column(Integer,nullable=True)
    oscar_nominated=Column(Boolean)
    production_house=Column(String,nullable=False)
    release_year=Column(Date,nullable=False)
    
    # actor_id=Column(Integer,ForeignKey("actors.actor_id")) 
    # actors=relationship("Actor",back_populates="movies")
    
    actors=relationship("Actor", secondary=movie_actor,back_populates="movies")
    
    

    
    
