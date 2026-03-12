from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

import shutil
import os

from app.ingestion import process_pdf
from app.rag import ask_question


app = FastAPI()

# templates
templates = Jinja2Templates(directory="app/templates")

# static files (css/js)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# document storage
DOCUMENT_FOLDER = "documents"
os.makedirs(DOCUMENT_FOLDER, exist_ok=True)


# Home page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        "upload.html",
        {"request": request}
    )


# Chat page
@app.get("/chat", response_class=HTMLResponse)
def chat(request: Request):

    return templates.TemplateResponse(
        "chat.html",
        {"request": request}
    )


# Upload PDF
@app.post("/upload", response_class=HTMLResponse)
async def upload_file(request: Request, file: UploadFile = File(...)):

    file_path = os.path.join(DOCUMENT_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # process and create embeddings
    process_pdf(file_path)

    return templates.TemplateResponse(
        "upload.html",
        {
            "request": request,
            "message": f"{file.filename} uploaded and processed successfully!"
        }
    )


# Ask question API
@app.post("/ask")
async def ask(data: dict):

    question = data.get("question")

    if not question:
        return JSONResponse(
            {"answer": "Please enter a valid question."}
        )

    answer = ask_question(question)

    return JSONResponse(
        {"answer": answer}
    )