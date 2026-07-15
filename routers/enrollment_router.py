from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from sqlalchemy.orm import Session
from sqlalchemy import func

from database.database import get_db

from models.student import Student
from models.course import Course
from models.enrollment import Enrollment

from schemas.enrollment_schema import (
    EnrollmentCreate,
    EnrollmentResponse
)

router = APIRouter()

@router.post(
    "/enrollments",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_enrollment(
    data: EnrollmentCreate,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(Student.id == data.student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    course = db.query(Course).filter(Course.id == data.course_id).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=400,
            detail="Student is inactive"
        )

    if course.status != "OPEN":
        raise HTTPException(
            status_code=400,
            detail="Course is closed"
        )

    existed = db.query(Enrollment).filter(
        Enrollment.student_id == data.student_id,
        Enrollment.course_id == data.course_id
    ).first()

    if existed:
        raise HTTPException(
            status_code=400,
            detail="Student already enrolled"
        )

    total = db.query(func.count(Enrollment.id)).filter(
        Enrollment.course_id == data.course_id
    ).scalar()

    if total >= course.max_students:
        raise HTTPException(
            status_code=400,
            detail="Course is full"
        )

    enrollment = Enrollment(
        student_id=data.student_id,
        course_id=data.course_id
    )

    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)

    return enrollment

@router.get(
    "/students/{student_id}/courses"
)
def get_student_courses(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(Student.id == student_id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    courses = []
    for enrollment in student.enrollments:
        courses.append({
            "id": enrollment.course.id,
            "name": enrollment.course.name
        })
    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "courses": courses
    }