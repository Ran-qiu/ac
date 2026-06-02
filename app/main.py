from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.api.router import api_router

app = FastAPI(title="Task Management Template")


@app.get("/", response_class=FileResponse)
def root() -> FileResponse:
    template_path = Path(__file__).resolve().parent / "templates" / "task_dashboard.html"
    return FileResponse(template_path)


app.include_router(api_router)
