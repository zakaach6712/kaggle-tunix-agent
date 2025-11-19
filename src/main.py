from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse

app = FastAPI(title="PDF Knowledge Agent", version="0.1")

@app.get("/")
async def root():
    return {"message": "PDF Knowledge Agent is running 🚀"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        return JSONResponse({"error": "Only PDF files are supported"}, status_code=400)

    # placeholder until we add agent logic
    content = await file.read()
    file_size_kb = round(len(content) / 1024, 2)
    return {"message": "PDF uploaded successfully", "filename": file.filename, "size_kb": file_size_kb}
