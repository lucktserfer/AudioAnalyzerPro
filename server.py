from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
import os
import uuid
import shutil
import json


from audio_engine import analyze_audio
from tonal_engine import detect_key
from mastering_engine import true_peak
from feedback_engine import generate_feedback
from report_builder import build_final_report


app = FastAPI(
    title="AudioAnalyzer Pro Online",
    version="1.0"
)


UPLOAD_DIR = "uploads"
REPORT_DIR = "reports"


os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


os.makedirs(
    REPORT_DIR,
    exist_ok=True
)



@app.get("/")
def home():

    return {

        "service":
        "AudioAnalyzer Pro Online",

        "status":
        "ready"

    }



@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...)
):


    uid = str(
        uuid.uuid4()
    )


    filename = (
        uid
        +
        "_"
        +
        file.filename
    )


    audio_path = os.path.join(
        UPLOAD_DIR,
        filename
    )


    with open(
        audio_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )



    # -----------------------
    # MAIN AUDIO ENGINE
    # -----------------------

    report = analyze_audio(
        audio_path
    )



    # -----------------------
    # KEY DETECTION
    # -----------------------

    report["tonal"] = detect_key(
        audio_path
    )



    # -----------------------
    # TRUE PEAK
    # -----------------------

    import librosa

    audio, sr = librosa.load(
        audio_path,
        sr=None
    )


    report["mastering"] = true_peak(
        audio
    )



    # -----------------------
    # AI FEEDBACK
    # -----------------------

    report["feedback"] = generate_feedback(
        report
    )



    report["filename"] = (
        file.filename
    )



    json_name = (
        uid
        +
        "_report.json"
    )


    json_path = os.path.join(
        REPORT_DIR,
        json_name
    )



    with open(
        json_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            report,
            f,
            indent=4,
            ensure_ascii=False
        )



    # HTML report

    html_path = build_final_report(
        json_path
    )



    return {

        "status":
        "completed",


        "report":
        report,


        "json":
        "/download/json/" 
        + json_name,


        "html":
        "/download/html/"
        +
        os.path.basename(
            html_path
        )

    }




@app.get(
"/download/json/{filename}"
)

def download_json(
    filename
):

    return FileResponse(
        os.path.join(
            REPORT_DIR,
            filename
        ),
        media_type=
        "application/json"
    )




@app.get(
"/download/html/{filename}"
)

def download_html(
    filename
):

    return FileResponse(
        os.path.join(
            REPORT_DIR,
            filename
        ),
        media_type=
        "text/html"
    )