import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse

from app.agent import create_runner, analyze_document
from app.schemas import AnalysisResponse

load_dotenv()

SUPPORTED_MIME_TYPES = {
    "application/pdf": "pdf",
    "image/jpeg": "image",
    "image/jpg": "image",
    "image/png": "image",
    "image/webp": "image",
    "text/plain": "text",
    "text/markdown": "text",
}

MAX_FILE_SIZE_MB = 20


@asynccontextmanager
async def lifespan(app: FastAPI):
    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError("GOOGLE_API_KEY environment variable is not set.")
    app.state.runner = create_runner()
    yield


app = FastAPI(
    title="Document Intelligence Agent",
    description="Multimodal enterprise document extraction powered by Gemini and Google ADK.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze(file: UploadFile = File(...)):
    content_type = file.content_type or ""

    if content_type not in SUPPORTED_MIME_TYPES:
        raise HTTPException(
            status_code=415,
            detail=f"Unsupported file type: {content_type}. Supported: {list(SUPPORTED_MIME_TYPES.keys())}",
        )

    file_bytes = await file.read()

    if len(file_bytes) > MAX_FILE_SIZE_MB * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail=f"File too large. Maximum size is {MAX_FILE_SIZE_MB}MB.",
        )

    if len(file_bytes) == 0:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    result = await analyze_document(
        runner=app.state.runner,
        file_bytes=file_bytes,
        mime_type=content_type,
        filename=file.filename or "document",
    )

    doc_type = result.get("document_type", "unknown")
    extracted = result.get("extracted_data", {})

    summary = _build_summary(doc_type, extracted, file.filename or "document")

    return AnalysisResponse(
        document_type=doc_type,
        filename=file.filename or "document",
        extracted_data=extracted,
        summary=summary,
    )


def _build_summary(doc_type: str, data: dict, filename: str) -> str:
    if doc_type == "invoice":
        vendor = data.get("vendor_name") or "Unknown vendor"
        total = data.get("total_amount") or "unknown amount"
        currency = data.get("currency") or ""
        inv_num = data.get("invoice_number") or "N/A"
        return f"Invoice #{inv_num} from {vendor} for {currency} {total}."
    elif doc_type == "contract":
        parties = data.get("parties") or []
        ctype = data.get("contract_type") or "Agreement"
        party_str = " and ".join(parties) if parties else "unknown parties"
        return f"{ctype} between {party_str}."
    else:
        title = data.get("document_title") or filename
        summary_text = data.get("summary") or "No summary available."
        return f"{title}: {summary_text}"
