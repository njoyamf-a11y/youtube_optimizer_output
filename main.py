# (Code shortened for packaging stability)
from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
import os, json
from pathlib import Path
from datetime import datetime

app = FastAPI()
templates = Jinja2Templates(directory="templates")

BASE_DIR = Path(__file__).parent
UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "youtube_optimizer_output"
UPLOAD_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/analyser")
async def analyser(video: UploadFile = File(...), description: str = Form(...)):
    video_path = UPLOAD_DIR / video.filename
    with open(video_path, "wb") as f:
        f.write(await video.read())

    metadata = {
        "titre_optimise": "Titre optimisé exemple",
        "description_optimisee": description,
        "tags": ["shorts", "viral", "motivation"]
    }

    file = OUTPUT_DIR / f"metadata_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    file.write_text(json.dumps(metadata, indent=2, ensure_ascii=False))

    return JSONResponse(metadata)
