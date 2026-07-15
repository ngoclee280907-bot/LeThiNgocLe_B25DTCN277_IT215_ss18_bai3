from fastapi import FastAPI

from database.database import engine
from database.database import Base

from models.student import Student
from models.course import Course
from models.enrollment import Enrollment

from routers.enrollment_router import router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)