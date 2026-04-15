from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:abcdef12@localhost:5432/NGINX"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)







