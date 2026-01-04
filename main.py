from fastapi import FastAPI, UploadFile, File, Form
import shutil
import uuid

from parser import parse_pdf
from checks import run_all_checks
from report import generate_report
from pdf_report import create_pdf_report


from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

from fastapi.responses import FileResponse
from pdf_report import create_pdf_report

app = FastAPI(title="IEEE Compliance Checker")

app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    with open("frontend/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/upload")
async def upload_paper(file: UploadFile = File(...),
                       standard: str = Form("ieee")):
    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files allowed"}

    file_id = str(uuid.uuid4())
    path = f"/tmp/{file_id}.pdf"

    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    parsed = parse_pdf(path)
    results = run_all_checks(parsed,standard)
    report = generate_report(results)

    return report
# {
#         "filename": file.filename,
#         "pages": parsed["pages"],
#         "sections_found": parsed["sections"],
#         "report": report
#     }


@app.post("/upload-and-report")
async def upload_and_generate_report(file: UploadFile = File(...),
                                     standard: str = Form("ieee")):
    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files allowed"}

    import uuid, shutil, os

    file_id = str(uuid.uuid4())
    pdf_path = f"/tmp/{file_id}.pdf"
    report_path = f"/tmp/{file_id}_report.pdf"

    with open(pdf_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    parsed = parse_pdf(pdf_path)
    results = run_all_checks(parsed,standard)
    report = create_pdf_report(results)

    create_pdf_report(file.filename, parsed, report, report_path)

    return generate_report(report)

# FileResponse(
#         report_path,
#         media_type="application/pdf",
#         filename="IEEE_Compliance_Report.pdf"
#     )
