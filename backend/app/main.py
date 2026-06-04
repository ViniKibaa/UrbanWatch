from fastapi import FastAPI
from app.routes.urban import router

app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "UrbanWatch funcionando"
    }