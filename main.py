from fastapi import FastAPI
from app.routes.issues import router as issues_router
from app.middleware.timer import timing_middleware
app = FastAPI()
app.include_router(issues_router)
app.middleware("http")(timing_middleware)