from fastapi import FastAPI
from app.routing.user_routing import router as user_router

app = FastAPI()
app.include_router(user_router)


