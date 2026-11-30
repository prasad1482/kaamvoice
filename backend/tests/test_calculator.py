import pytest
from decimal import Decimal
from pydantic import ValidationError

from app.schemas import QuotationCreate
from app.services.calculator import calculate_quotation


@pytest.mark.parametrize(
    "material, labour, markup, expected",
    [
        (12000, 8000, 15, "23000.00"),
        (12000, 8000, 0, "20000.00"),
        (0, 8000, 15, "9200.00"),
        ("100.25", "50.50", 10, "165.83"),
    ]
)
def test_quotation_calculation(
    material, labour, markup, expected
):
    data = QuotationCreate(
        customer_name="Ravi",
        service_type="Painting",
        material_cost=material,
        labour_cost=labour,
        markup_percentage=markup
    )

    result = calculate_quotation(data)

    assert result.final_amount == Decimal(expected)


def test_negative_material_cost():
    with pytest.raises(ValidationError):
        QuotationCreate(
            customer_name="Ravi",
            service_type="Painting",
            material_cost=-500,
            labour_cost=8000,
            markup_percentage=15
        )


def test_empty_customer_name():
    with pytest.raises(ValidationError):
        QuotationCreate(
            customer_name="",
            service_type="Painting",
            material_cost=12000,
            labour_cost=8000,
            markup_percentage=15
        )