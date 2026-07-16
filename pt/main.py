from fastapi import FastAPI

from routers.courses import router as course_router
from database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(course_router)