from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from ai.pdf_loader import load_pdf
from ai.embeddings import create_vector_db
from ai.qa import ask_question

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

vector_db = None

@app.get("/")
def root():
    return {"status": "PDF AI Chatbot backend running"}

@app.post("/upload-pdf")
async def upload_pdf(file: UploadFile = File(...)):
    global vector_db
    text = load_pdf(file)
    vector_db = create_vector_db(text)
    return {"message": "PDF uploaded and trained successfully"}

@app.post("/ask")
async def ask(query: str):
    if vector_db is None:
        raise HTTPException(status_code=400, detail="Upload PDF first")
    answer = ask_question(query, vector_db)
    return {"answer": answer}
