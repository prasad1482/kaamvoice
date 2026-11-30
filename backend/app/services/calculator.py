from decimal import Decimal, ROUND_HALF_UP
from app.schemas import QuotationCreate, QuotationResponse


def calculate_quotation(
    data: QuotationCreate
) -> QuotationResponse:

    precision = Decimal("0.01")

    material_cost = data.material_cost.quantize(
        precision, rounding=ROUND_HALF_UP
    )

    labour_cost = data.labour_cost.quantize(
        precision, rounding=ROUND_HALF_UP
    )

    total_cost = material_cost + labour_cost

    profit_amount = (
        total_cost * data.markup_percentage / Decimal("100")
    ).quantize(precision, rounding=ROUND_HALF_UP)

    final_amount = total_cost + profit_amount

    return QuotationResponse(
        **data.model_dump(
            exclude={"material_cost", "labour_cost"}
        ),
        material_cost=material_cost,
        labour_cost=labour_cost,
        total_cost=total_cost,
        profit_amount=profit_amount,
        final_amount=final_amount
    )