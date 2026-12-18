from fastapi import FastAPI

from fastapi.responses import HTMLResponse
from fastapi_blog.app.routers.workorders import router

from fastapi_blog.app.repositories.workorder import InMemoryWorkOrderRepo
from contextlib import asynccontextmanager
from enum import StrEnum


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Application starting work order tracker")

    app.state.repository = InMemoryWorkOrderRepo()
    
    yield

    print("stoping wororder application")





def create_app()-> FastAPI:

   app= FastAPI(
       title="Work Order tarcker",
       version="1.0.0",
       description="FastAPI workorder managemnt API",
       lifespan=lifespan
   )

   app.include_router(router)

   return app

app= create_app()

# app= FastAPI(
#     title="Work Order tracker",
#     version="1.0.0"
# )



# posts: list[dict] = [
# {
# "id": 1,
# "author": "Corey Schafer",
# "title": "FastAPI is Awesome",
# "content": "This framework is really easy to use and super fast.",
# "date_posted": "April 20, 2025",
# },
# {
# "id": 2,
# "author": "Jane Doe",
# "title": "Python is Great for Web Development",
# "content": "Python is a great language for web development, and FastAPI makes it even better.",
# "date_posted": "April 21, 2025",
# }

# ]

# @app.get("/", response_class=HTMLResponse)
# @app.get("/posts", response_class=HTMLResponse)
# def home():
#     return f"<h1>{posts[0]['title']}</h1>"

# @app.get("/api/posts")
# def get_posts():
#     return posts

# class ModelName(StrEnum):
#     alex="alex"
#     rest="reset"
#     chlomeme="chlomeme"

# @app.get("/models/{model_name}")
# async def getmodel(model_name: ModelName):
#     if model_name is ModelName.alex:
#         return {"model_name": model_name,"message": "Deep Learning"}
#     elif model_name.value=="reset":
#         return {"model_name": model_name,"message": "Deep Learning ho gayi"}
#     else:
#         return {"model_name": model_name,"message": "Have some residents"}

# app.include_router(router)
# app.state.repository=InMemoryWorkOrderRepo()

