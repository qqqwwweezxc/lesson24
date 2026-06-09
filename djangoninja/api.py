from ninja import NinjaAPI

api = NinjaAPI(docs_url='/docs/')

from tasks.api import router as tasks_router
from shop.api import router as shop_router
from movie.api import router as movie_router
from blog.api import router as blog_router
from server.api import router as server_router
from book.api import router as book_router
from education.api import router as education_router


api.add_router("/tasks/", tasks_router)
api.add_router("/shop/", shop_router)
api.add_router("/movie/", movie_router)
api.add_router("/blog/", blog_router)
api.add_router("/server/", server_router)
api.add_router("/book/", book_router)
api.add_router("/education/", education_router)
