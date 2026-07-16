from sqlalchemy.orm import Session
from sqlalchemy import asc

from models.courses import CourseModel
from models.students import StudentModel
from models.enrollments import EnrollmentModel

def get_students_of_course(course_id: int, db: Session):
    course = db.query(CourseModel).filter(
        CourseModel.id == course_id
    ).first()
    if not course:
        return 'COURSE_NOT_FOUND'
    students = db.query(StudentModel).join(EnrollmentModel).filter(
            EnrollmentModel.course_id == course_id,
            EnrollmentModel.status.in_(['STUDYING', 'COMPLETED']),
            StudentModel.status == 'ACTIVE'
        ).distinct().order_by(asc(StudentModel.full_name)).all()

    return {
        'course_id': course.id,
        'course_name': course.name,
        'total_students': len(students),
        'students': students
    }