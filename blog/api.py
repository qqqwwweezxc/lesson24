from ninja import Router
from typing import List

from .models import Post, Comment, Tag
from .schema import *

router = Router()


@router.get("/", response=List[PostSchema])
def get_posts(request):
    return Post.objects.all()


@router.post("/")
def create_post(
        request,
        payload: PostCreateSchema
):

    if not request.user.is_authenticated:
        return {"error": "Login required"}

    post = Post.objects.create(
        title=payload.title,
        content=payload.content,
        author=request.user
    )

    return {
        "success": True,
        "id": post.id
    }


@router.get("/{post_id}")
def get_post(request, post_id: int):
    return Post.objects.get(id=post_id)


@router.put("/{post_id}")
def update_post(
        request,
        post_id: int,
        payload: PostCreateSchema
):

    post = Post.objects.get(id=post_id)

    if post.author != request.user:
        return {"error": "Forbidden"}

    post.title = payload.title
    post.content = payload.content

    post.save()

    return {"success": True}


@router.delete("/{post_id}")
def delete_post(
        request,
        post_id: int
):

    post = Post.objects.get(id=post_id)

    if post.author != request.user:
        return {"error": "Forbidden"}

    post.delete()

    return {"success": True}


@router.post("/{post_id}/comments")
def add_comment(
        request,
        post_id: int,
        payload: CommentCreateSchema
):

    Comment.objects.create(
        post_id=post_id,
        author=payload.author,
        text=payload.text
    )

    return {"success": True}


@router.post("/{post_id}/tags")
def add_tag(
        request,
        post_id: int,
        tag_id: int
):

    post = Post.objects.get(id=post_id)
    tag = Tag.objects.get(id=tag_id)

    post.tags.add(tag)

    return {"success": True}


@router.post("/tags")
def create_tag(
        request,
        payload: TagCreateSchema
):

    tag = Tag.objects.create(
        name=payload.name
    )

    return {
        "success": True,
        "id": tag.id
    }


