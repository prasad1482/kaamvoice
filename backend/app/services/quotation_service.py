from decimal import Decimal, ROUND_HALF_UP

from sqlalchemy.orm import Session

from app.models import Quotation
from app.schemas import QuotationCreate, QuotationSaved
from app.services.calculator import calculate_quotation


def to_paise(amount: Decimal) -> int:

    return int(
        (amount * Decimal("100")).quantize(
            Decimal("1"),
            rounding=ROUND_HALF_UP
        )
    )


def to_rupees(amount: int) -> Decimal:

    return (
        Decimal(amount) / Decimal("100")
    ).quantize(Decimal("0.01"))


def serialize_quotation(
    record: Quotation
) -> QuotationSaved:

    return QuotationSaved(
        id=record.id,
        customer_name=record.customer_name,
        service_type=record.service_type,
        description=record.description or "",
        material_cost=to_rupees(record.material_cost),
        labour_cost=to_rupees(record.labour_cost),
        markup_percentage=Decimal(
            record.markup_percentage
        ),
        total_cost=to_rupees(record.total_cost),
        profit_amount=to_rupees(record.profit_amount),
        final_amount=to_rupees(record.final_amount),
        created_at=record.created_at
    )


def save_quotation(
    data: QuotationCreate,
    db: Session
) -> QuotationSaved:

    calculated = calculate_quotation(data)

    record = Quotation(
        customer_name=calculated.customer_name,
        service_type=calculated.service_type,
        description=calculated.description,
        material_cost=to_paise(calculated.material_cost),
        labour_cost=to_paise(calculated.labour_cost),
        markup_percentage=str(
            calculated.markup_percentage
        ),
        total_cost=to_paise(calculated.total_cost),
        profit_amount=to_paise(calculated.profit_amount),
        final_amount=to_paise(calculated.final_amount)
    )

    try:
        db.add(record)
        db.commit()
        db.refresh(record)

    except Exception:
        db.rollback()
        raise

    return serialize_quotation(record)