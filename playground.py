import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, Column, String, Integer
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is missing. Add it to the project's .env file.")

engine = create_engine(DATABASE_URL)
with engine.connect() as conn:
    version = conn.execute(text("SELECT version()")).scalar()
    print(f"Connected to {version.split(',')[0]}")

class Base(DeclarativeBase):
    pass

class StudentDB(Base):
    __tablename__ = "student_records"
    id      = Column(String, primary_key=True)
    name    = Column(String(50), nullable=False)
    age     = Column(Integer, nullable=False)
    course  = Column(String(50), nullable=False)
    marks   = Column(Integer, nullable=False)
    email   = Column(String, unique=True, nullable=False)

    #bind=engine -> every session travels to this road
Base.metadata.create_all(bind=engine)
print("Table ready...")  
#Step 4: Session = One Visit, Open, do work, commit, close
SessionLocal = sessionmaker(bind=engine)

with SessionLocal() as db:
    aarav = db.get(StudentDB, "S001")
    if aarav is None:
        aarav = StudentDB(id="S001",
                          name="Aarav Sharma",
                          age=25,
                          course="Python",
                          marks=80,
                          email="Arav@example.com")
        db.add(aarav)
        db.commit()
        db.refresh(aarav)

    aarav.course= "Django"
    db.commit()
    print(aarav.course)

    
