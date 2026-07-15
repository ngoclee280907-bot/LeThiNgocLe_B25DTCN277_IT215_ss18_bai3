from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from database.database import Base

class Enrollment(Base):
    __tablename__ = "enrollments"
    id = Column(Integer, primary_key=True, index=True)  
    student_id = Column(Integer,ForeignKey("students.id"))
    course_id = Column(Integer,ForeignKey("courses.id"))
    enrolled_at = Column(DateTime,server_default=func.now())    
    student = relationship("Student",back_populates="enrollments")
    course = relationship("Course",back_populates="enrollments")