from sqlalchemy import Column, Integer, String
from fastapi_backend.database import engine
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Log(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True, index=True)
    ip = Column(String)
    timestamp = Column(String)
    method = Column(String)
    url = Column(String)
    http_version = Column(String)
    status = Column(Integer)
    size = Column(Integer)
    user_agent = Column(String)
    anomaly = Column(Integer)

Base.metadata.create_all(bind=engine)






































