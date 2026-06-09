from django.db import models


class Student(models.Model):

    first_name = models.CharField(max_length=100)

    last_name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Course(models.Model):

    title = models.CharField(max_length=255)

    description = models.TextField()

    def __str__(self):
        return self.title


class Enrollment(models.Model):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    grade = models.FloatField(
        null=True,
        blank=True
    )

    class Meta:
        unique_together = (
            "student",
            "course"
        )