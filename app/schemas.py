from pydantic import BaseModel, model_validator

from decimal import Decimal
from datetime import date

class LineItem(BaseModel):
    description: str
    quantity: Decimal
    unit_price:Decimal
    total: Decimal

class Invoice(BaseModel):
    supplier: str
    invoice_number: str | None = None
    issue_date: date
    currency: str
    total: Decimal
    vat: Decimal | None = None
    line_items: list[LineItem]

    @model_validator(mode="after")
    def chekc_totals(self):
        lines_sum = sum(item.total for item in self.line_items)
        if self.line_items and lines_sum + (self.vat or 0) != self.total:
            raise ValueError(f"Total {self.total} does not match sum of line items {lines_sum} + VAT {self.vat}")
        return self