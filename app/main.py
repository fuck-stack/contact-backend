from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.core.exceptions import add_exception_handlers

app = FastAPI(title="Contact API", version="1.0", docs_url="/docs")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")
add_exception_handlers(app)

@app.get("/")
async def root():
    return {"message": "Contact API is running"}