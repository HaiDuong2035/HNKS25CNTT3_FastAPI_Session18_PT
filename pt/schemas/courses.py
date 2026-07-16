from pydantic import BaseModel
from schemas.students import StudentResponse

class CourseStudentsResponse(BaseModel):
    course_id: int
    course_name: str
    total_students: int
    students: list[StudentResponse]