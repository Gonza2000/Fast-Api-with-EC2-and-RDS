from sqlmodel import create_engine, SQLModel, Session, create_engine
from typing import Annotated
from fastapi import Depends

DATABASE_URL = "postgresql://postgres:Suckmydick12@database-2.cpmyiiio8l63.us-east-2.rds.amazonaws.com:5432/primeraBaseDatos"
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
    yield

def get_session():
    with Session(engine) as session:
        yield session
        
SessionDep= Annotated[Session,Depends(get_session)]