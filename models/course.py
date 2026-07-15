from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database.database import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    max_students = Column(Integer)
    status = Column(String(20))

    enrollments = relationship(
        "Enrollment",
        back_populates="course"
    )