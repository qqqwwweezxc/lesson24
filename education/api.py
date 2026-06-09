from ninja import Router
from django.db.models import Avg

from .models import (
    Student,
    Course,
    Enrollment
)

from .schema import *

router = Router()


@router.get("/students")
def get_students(request):
    return Student.objects.all()


@router.post("/students")
def create_student(
        request,
        payload: StudentCreateSchema
):

    student = Student.objects.create(
        first_name=payload.first_name,
        last_name=payload.last_name,
        email=payload.email
    )

    return {
        "success": True,
        "id": student.id
    }


@router.get("/students/{student_id}")
def get_student(
        request,
        student_id: int
):
    return Student.objects.get(
        id=student_id
    )


@router.put("/students/{student_id}")
def update_student(
        request,
        student_id: int,
        payload: StudentCreateSchema
):

    student = Student.objects.get(
        id=student_id
    )

    student.first_name = payload.first_name
    student.last_name = payload.last_name
    student.email = payload.email

    student.save()

    return {"success": True}


@router.delete("/students/{student_id}")
def delete_student(
        request,
        student_id: int
):

    Student.objects.get(
        id=student_id
    ).delete()

    return {"success": True}


@router.get("/courses")
def get_courses(request):
    return Course.objects.all()


@router.post("/courses")
def create_course(
        request,
        payload: CourseCreateSchema
):

    course = Course.objects.create(
        title=payload.title,
        description=payload.description
    )

    return {
        "success": True,
        "id": course.id
    }


@router.delete("/courses/{course_id}")
def delete_course(
        request,
        course_id: int
):

    Course.objects.get(
        id=course_id
    ).delete()

    return {"success": True}


@router.post("/enroll")
def enroll_student(
        request,
        payload: EnrollmentSchema
):

    enrollment, created = (
        Enrollment.objects.get_or_create(
            student_id=payload.student_id,
            course_id=payload.course_id
        )
    )

    return {
        "success": True,
        "created": created
    }


@router.put(
    "/courses/{course_id}/students/{student_id}/grade"
)
def set_grade(
        request,
        course_id: int,
        student_id: int,
        payload: GradeSchema
):

    enrollment = Enrollment.objects.get(
        course_id=course_id,
        student_id=student_id
    )

    enrollment.grade = payload.grade
    enrollment.save()

    return {"success": True}


@router.get(
    "/courses/{course_id}/average"
)
def average_grade(
        request,
        course_id: int
):

    avg = (
        Enrollment.objects.filter(
            course_id=course_id
        )
        .aggregate(
            average=Avg("grade")
        )
    )

    return avg