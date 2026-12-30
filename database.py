from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker ,declarative_base
import os
import dotenv
dotenv.load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine=create_engine(DATABASE_URL)

session=sessionmaker(autoflush=False,autocommit=False,bind=engine)
Base=declarative_base()


def connect_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

