# ORM
# Technika programistyczna pozwalająca odwzorować
# rekordy i tabele relacyjnej bazy danych jako obiekty w językach obiektowych

# sqlalchemy, pewee
# django orm

# pip install sqlalchemy
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()


# model, encja
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(Integer)


# echo=True - podgląd logów bazy danych
engine = create_engine('sqlite:///my_database.db', echo=True)

Base.metadata.create_all(engine)
# CREATE TABLE users (
# 	id INTEGER NOT NULL,
# 	name VARCHAR,
# 	age INTEGER,
# 	PRIMARY KEY (id)
# )