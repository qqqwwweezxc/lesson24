from django.db import models
from django.contrib.auth.models import User


class Genre(models.Model):
    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.name


class Book(models.Model):

    title = models.CharField(max_length=255)

    author = models.CharField(max_length=255)

    description = models.TextField()

    genres = models.ManyToManyField(
        Genre,
        related_name="books"
    )

    available = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.title


class Rental(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE
    )

    rented_at = models.DateTimeField(
        auto_now_add=True
    )

    returned = models.BooleanField(
        default=False
    )