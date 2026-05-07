from pydantic import BaseModel
from typing import Optional, Any


class InvoiceFields(BaseModel):
    vendor_name: Optional[str] = None
    invoice_number: Optional[str] = None
    invoice_date: Optional[str] = None
    due_date: Optional[str] = None
    total_amount: Optional[str] = None
    currency: Optional[str] = None
    subtotal: Optional[str] = None
    tax_amount: Optional[str] = None
    line_items: list[dict] = []
    payment_terms: Optional[str] = None
    billing_address: Optional[str] = None
    notes: Optional[str] = None


class ContractFields(BaseModel):
    parties: list[str] = []
    effective_date: Optional[str] = None
    expiration_date: Optional[str] = None
    contract_type: Optional[str] = None
    key_obligations: list[str] = []
    termination_conditions: list[str] = []
    governing_law: Optional[str] = None
    jurisdiction: Optional[str] = None


class GeneralFields(BaseModel):
    document_title: Optional[str] = None
    summary: Optional[str] = None
    key_entities: list[str] = []
    dates_mentioned: list[str] = []
    key_figures: list[str] = []
    main_topics: list[str] = []


class AnalysisResponse(BaseModel):
    document_type: str
    filename: str
    extracted_data: dict[str, Any]
    summary: str
    processing_notes: Optional[str] = None
