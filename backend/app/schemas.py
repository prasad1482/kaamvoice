
from decimal import Decimal
from datetime import datetime
from pydantic import BaseModel, Field


# Quotation input schema
class QuotationCreate(BaseModel):
    customer_name: str = Field(min_length=1)
    service_type: str = Field(min_length=1)
    description: str = ""

    material_cost: Decimal = Field(ge=0)
    labour_cost: Decimal = Field(ge=0)
    markup_percentage: Decimal = Field(ge=0)


# Calculated quotation schema
class QuotationResponse(QuotationCreate):
    total_cost: Decimal
    profit_amount: Decimal
    final_amount: Decimal


# Saved database quotation schema
class QuotationSaved(QuotationResponse):
    id: int
    created_at: datetime


# AI extraction request schema
class ExtractionRequest(BaseModel):
    transcript: str = Field(
        min_length=1,
        max_length=5000
    )

    previous_data: dict | None = None


# AI-extracted quotation schema
class ExtractedQuotation(BaseModel):
    customer_name: str | None = None
    service_type: str | None = None
    description: str | None = None

    material_cost: float | None = None
    labour_cost: float | None = None
    markup_percentage: float | None = None


# AI extraction response schema
class ExtractionResponse(BaseModel):
    extracted_data: ExtractedQuotation
    missing_fields: list[str]
    is_complete: bool
