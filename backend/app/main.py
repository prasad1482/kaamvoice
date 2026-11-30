
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import Session
from google.genai import errors
from fastapi.responses import StreamingResponse
from app.services.pdf_generator import generate_quotation_pdf
from pathlib import Path
from fastapi.responses import FileResponse
from app.schemas import (
    QuotationCreate,
    QuotationResponse,
    ExtractionRequest,
    ExtractionResponse,
    QuotationSaved
)

from app.database import Base, engine, get_db
from app.models import Quotation

from app.services.calculator import calculate_quotation
from app.services.extractor import extract_quotation

from app.services.quotation_service import (
    save_quotation,
    serialize_quotation
)


# --------------------------------------------------
# Application initialization
# --------------------------------------------------

app = FastAPI(
    title="KaamVoice API",
    description="Voice-first business assistant for India",
    version="0.1.0"
)


# --------------------------------------------------
# CORS configuration
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


# --------------------------------------------------
# Database initialization
# --------------------------------------------------

Base.metadata.create_all(bind=engine)


# --------------------------------------------------
# Health check
# --------------------------------------------------

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "KaamVoice API"
    }


# --------------------------------------------------
# AI information extraction
# Supports initial input, clarification and correction
# --------------------------------------------------

@app.post(
    "/api/extract",
    response_model=ExtractionResponse
)
def extract_data(data: ExtractionRequest):

    try:
        return extract_quotation(
            data.transcript,
            data.previous_data
        )

    except RuntimeError:
        raise HTTPException(
            status_code=503,
            detail="AI extraction is not configured"
        )

    except (errors.APIError, ValueError) as e:

        print(
            f"AI extraction error: "
            f"{type(e).__name__}: {e}"
        )

        raise HTTPException(
            status_code=502,
            detail="AI extraction failed. Please try again."
        )


# --------------------------------------------------
# Preview quotation without saving
# --------------------------------------------------

@app.post(
    "/api/quotations/preview",
    response_model=QuotationResponse
)
def preview_quotation(data: QuotationCreate):

    return calculate_quotation(data)


# --------------------------------------------------
# Save confirmed quotation
# --------------------------------------------------

@app.post(
    "/api/quotations",
    response_model=QuotationSaved,
    status_code=201
)
def create_quotation(
    data: QuotationCreate,
    db: Session = Depends(get_db)
):

    return save_quotation(data, db)


# --------------------------------------------------
# Retrieve all saved quotations
# --------------------------------------------------

@app.get(
    "/api/quotations",
    response_model=list[QuotationSaved]
)
def get_quotations(
    db: Session = Depends(get_db)
):

    records = (
        db.query(Quotation)
        .order_by(Quotation.id.desc())
        .all()
    )

    return [
        serialize_quotation(record)
        for record in records
    ]


# --------------------------------------------------
# Retrieve a specific quotation
# --------------------------------------------------

@app.get(
    "/api/quotations/{quotation_id}",
    response_model=QuotationSaved
)
def get_quotation(
    quotation_id: int,
    db: Session = Depends(get_db)
):

    record = db.get(Quotation, quotation_id)

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Quotation not found"
        )

    return serialize_quotation(record)
@app.get("/api/quotations/{quotation_id}/pdf")
def download_quotation_pdf(
    quotation_id: int,
    db: Session = Depends(get_db)
):

    record = db.get(Quotation, quotation_id)

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Quotation not found"
        )

    quotation = serialize_quotation(record)

    pdf = generate_quotation_pdf(quotation)

    return StreamingResponse(
        pdf,
        media_type="application/pdf",
        headers={
            "Content-Disposition":
                f"attachment; filename=KV-{quotation_id:04d}.pdf"
        }
    )
@app.get("/", include_in_schema=False)
def serve_frontend():
    html_path = (
        Path(__file__).resolve().parent
        / "static"
        / "index.html"
    )

    return FileResponse(html_path)