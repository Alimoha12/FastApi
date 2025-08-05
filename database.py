from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

SQLAlchemy_DATABASE_URL = 'postgresql://postgres:505876@localhost/TodoApplicationDatabase'
#SQLAlchemy_DATABASE_URL = 'mysql+pymysql://root:505876@127.0.0.1:3307/TodoApplicationDatabase'

engine = create_engine(SQLAlchemy_DATABASE_URL)

sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
