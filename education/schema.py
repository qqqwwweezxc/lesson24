from ninja import Schema


class StudentCreateSchema(Schema):
    first_name: str
    last_name: str
    email: str


class CourseCreateSchema(Schema):
    title: str
    description: str


class EnrollmentSchema(Schema):
    student_id: int
    course_id: int


class GradeSchema(Schema):
    grade: float