from ninja import Router
from typing import List
from .models import Movie, Genre, Review
from .schema import *

router = Router()


@router.get("/", response=List[MovieSchema])
def get_movies(
        request,
        genre: str = None,
        min_rating: float = None,
        year: int = None,
        search: str = None
):

    movies = Movie.objects.all()

    if genre:
        movies = movies.filter(
            genres__name__icontains=genre
        )

    if min_rating:
        movies = movies.filter(
            rating__gte=min_rating
        )

    if year:
        movies = movies.filter(
            release_date__year=year
        )

    if search:
        movies = movies.filter(
            title__icontains=search
        )

    return movies


@router.post("/")
def create_movie(
        request,
        payload: MovieCreateSchema
):

    movie = Movie.objects.create(
        title=payload.title,
        description=payload.description,
        release_date=payload.release_date,
        rating=payload.rating
    )

    return {
        "success": True,
        "id": movie.id
    }


@router.get("/{movie_id}")
def get_movie(request, movie_id: int):
    return Movie.objects.get(id=movie_id)


@router.put("/{movie_id}")
def update_movie(
        request,
        movie_id: int,
        payload: MovieCreateSchema
):

    movie = Movie.objects.get(id=movie_id)

    movie.title = payload.title
    movie.description = payload.description
    movie.release_date = payload.release_date
    movie.rating = payload.rating

    movie.save()

    return {"success": True}


@router.delete("/{movie_id}")
def delete_movie(
        request,
        movie_id: int
):

    Movie.objects.get(
        id=movie_id
    ).delete()

    return {"success": True}


@router.post("/{movie_id}/genre")
def add_genre(
        request,
        movie_id: int,
        genre_id: int
):

    movie = Movie.objects.get(id=movie_id)
    genre = Genre.objects.get(id=genre_id)

    movie.genres.add(genre)

    return {"success": True}


@router.post("/{movie_id}/review")
def add_review(
        request,
        movie_id: int,
        payload: ReviewCreateSchema
):

    Review.objects.create(
        movie_id=movie_id,
        author=payload.author,
        text=payload.text,
        rating=payload.rating
    )

    return {"success": True}