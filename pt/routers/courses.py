from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from services.courses import get_students_of_course

router = APIRouter(prefix='/courses',tags=['Courses'])

@router.get('/{course_id}/students')
def get_course_students(course_id: int, db: Session = Depends(get_db)):
    result = get_students_of_course(course_id, db)
    if result == 'COURSE_NOT_FOUND':
        raise HTTPException(
            status_code=404,
            detail='Course not found'
        )
    return result