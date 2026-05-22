from fastapi import FastAPI
from ResultFlow.routes.student_routes import router

import uvicorn
import webbrowser
import time
import threading

app = FastAPI(
    title="Student Marks API",
    description="FastAPI project for managing student marks and results",
    version="1.0.0"
)

app.include_router(router)

def open_browser():
    time.sleep(1)
    webbrowser.open("http://127.0.0.1:8000/docs")

if __name__ == "__main__":

    threading.Thread(target=open_browser).start()

    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )