from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from .config import setting
SQLALCHEMY_DATABASE_URL=f'postgresql://{setting.database_username}:{setting.database_password}@{setting.database_hostname}:{setting.database_port}/{setting.database_name}'

engine=create_engine(SQLALCHEMY_DATABASE_URL)

SessisonLocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()


def get_db():
    db=SessisonLocal()
    try:
        yield db
    finally:
        db.close()
        

# while True:
#     try:
#         conn=psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='2021',cursor_factory=RealDictCursor)
#         cursor=conn.cursor()
#         print("Database connection was successful")
#         break;
#     except Exception as error:
#         print("Error while connecting to database",error)
#         time.sleep(3)


