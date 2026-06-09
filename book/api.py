from ninja import Router
from typing import List

from .models import Book, Genre, Rental
from .schema import *

router = Router()


@router.get("/", response=List[BookSchema])
def get_books(
        request,
        title: str = None,
        author: str = None,
        genre: str = None
):

    books = Book.objects.all()

    if title:
        books = books.filter(
            title__icontains=title
        )

    if author:
        books = books.filter(
            author__icontains=author
        )

    if genre:
        books = books.filter(
            genres__name__icontains=genre
        )

    return books


@router.post("/")
def create_book(
        request,
        payload: BookCreateSchema
):

    book = Book.objects.create(
        title=payload.title,
        author=payload.author,
        description=payload.description
    )

    return {
        "success": True,
        "id": book.id
    }


@router.get("/{book_id}")
def get_book(
        request,
        book_id: int
):

    return Book.objects.get(
        id=book_id
    )


@router.put("/{book_id}")
def update_book(
        request,
        book_id: int,
        payload: BookCreateSchema
):

    book = Book.objects.get(id=book_id)

    book.title = payload.title
    book.author = payload.author
    book.description = payload.description

    book.save()

    return {"success": True}


@router.delete("/{book_id}")
def delete_book(
        request,
        book_id: int
):

    Book.objects.get(
        id=book_id
    ).delete()

    return {"success": True}


@router.post("/genres")
def create_genre(
        request,
        payload: GenreCreateSchema
):

    genre = Genre.objects.create(
        name=payload.name
    )

    return {
        "success": True,
        "id": genre.id
    }


@router.post("/{book_id}/genres")
def add_genre(
        request,
        book_id: int,
        genre_id: int
):

    book = Book.objects.get(id=book_id)

    genre = Genre.objects.get(id=genre_id)

    book.genres.add(genre)

    return {"success": True}


@router.post("/{book_id}/rent")
def rent_book(
        request,
        book_id: int
):

    if not request.user.is_authenticated:
        return {
            "error": "Login required"
        }

    book = Book.objects.get(id=book_id)

    if not book.available:
        return {
            "error": "Book unavailable"
        }

    Rental.objects.create(
        user=request.user,
        book=book
    )

    book.available = False
    book.save()

    return {
        "success": True
    }


@router.post("/{book_id}/return")
def return_book(
        request,
        book_id: int
):

    rental = Rental.objects.filter(
        user=request.user,
        book_id=book_id,
        returned=False
    ).first()

    if not rental:
        return {
            "error": "Rental not found"
        }

    rental.returned = True
    rental.save()

    rental.book.available = True
    rental.book.save()

    return {
        "success": True
    }


