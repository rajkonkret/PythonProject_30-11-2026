# ORM
# Technika programistyczna pozwalająca odwzorować
# rekordy i tabele relacyjnej bazy danych jako obiekty w językach obiektowych

# sqlalchemy, pewee
# django orm

# pip install sqlalchemy
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base
