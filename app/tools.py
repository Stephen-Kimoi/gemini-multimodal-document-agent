from typing import Optional
from google.adk.tools.tool_context import ToolContext


def save_invoice_extraction(
    tool_context: ToolContext,
    vendor_name: Optional[str] = None,
    invoice_number: Optional[str] = None,
    invoice_date: Optional[str] = None,
    due_date: Optional[str] = None,
    total_amount: Optional[str] = None,
    currency: Optional[str] = None,
    subtotal: Optional[str] = None,
    tax_amount: Optional[str] = None,
    line_items: Optional[list[str]] = None,
    payment_terms: Optional[str] = None,
    billing_address: Optional[str] = None,
    notes: Optional[str] = None,
) -> str:
    """Save structured data extracted from an invoice document.

    Call this tool when the document is an invoice or bill.

    Args:
        vendor_name: Name of the vendor or supplier issuing the invoice.
        invoice_number: Unique invoice identifier or number.
        invoice_date: Date the invoice was issued (ISO format preferred).
        due_date: Payment due date (ISO format preferred).
        total_amount: Total amount due including taxes.
        currency: Currency code (e.g. USD, EUR, KES).
        subtotal: Subtotal before taxes.
        tax_amount: Tax amount applied.
        line_items: Each item as a string: "Description | Qty | Unit Price | Total".
        payment_terms: Payment terms such as Net 30, Due on receipt, etc.
        billing_address: Billing address of the recipient.
        notes: Any additional notes or payment instructions on the invoice.

    Returns:
        Confirmation string.
    """
    tool_context.state["extraction_result"] = {
        "document_type": "invoice",
        "extracted_data": {
            "vendor_name": vendor_name,
            "invoice_number": invoice_number,
            "invoice_date": invoice_date,
            "due_date": due_date,
            "total_amount": total_amount,
            "currency": currency,
            "subtotal": subtotal,
            "tax_amount": tax_amount,
            "line_items": line_items or [],
            "payment_terms": payment_terms,
            "billing_address": billing_address,
            "notes": notes,
        },
    }
    return "Invoice extraction saved."


def save_contract_extraction(
    tool_context: ToolContext,
    parties: Optional[list[str]] = None,
    effective_date: Optional[str] = None,
    expiration_date: Optional[str] = None,
    contract_type: Optional[str] = None,
    key_obligations: Optional[list[str]] = None,
    termination_conditions: Optional[list[str]] = None,
    governing_law: Optional[str] = None,
    jurisdiction: Optional[str] = None,
) -> str:
    """Save structured data extracted from a contract or legal agreement.

    Call this tool when the document is a contract, agreement, MOU, NDA, or similar legal document.

    Args:
        parties: List of party names involved in the contract.
        effective_date: Date the contract takes effect (ISO format preferred).
        expiration_date: Date the contract expires (ISO format preferred).
        contract_type: Type of contract (e.g. NDA, Service Agreement, Employment Contract).
        key_obligations: List of key obligations or responsibilities for each party.
        termination_conditions: List of conditions under which the contract can be terminated.
        governing_law: The law or jurisdiction governing the contract.
        jurisdiction: The jurisdiction for resolving disputes.

    Returns:
        Confirmation string.
    """
    tool_context.state["extraction_result"] = {
        "document_type": "contract",
        "extracted_data": {
            "parties": parties or [],
            "effective_date": effective_date,
            "expiration_date": expiration_date,
            "contract_type": contract_type,
            "key_obligations": key_obligations or [],
            "termination_conditions": termination_conditions or [],
            "governing_law": governing_law,
            "jurisdiction": jurisdiction,
        },
    }
    return "Contract extraction saved."


def save_general_extraction(
    tool_context: ToolContext,
    document_title: Optional[str] = None,
    summary: Optional[str] = None,
    key_entities: Optional[list[str]] = None,
    dates_mentioned: Optional[list[str]] = None,
    key_figures: Optional[list[str]] = None,
    main_topics: Optional[list[str]] = None,
) -> str:
    """Save structured data extracted from a general document, report, image, or plain text.

    Call this tool for documents that are not invoices or contracts — including scanned images,
    reports, memos, emails, and plain text files.

    Args:
        document_title: Title or inferred title of the document.
        summary: 2-3 sentence summary of the document content.
        key_entities: List of important people, organizations, or products mentioned.
        dates_mentioned: List of any dates referenced in the document.
        key_figures: List of important numbers, amounts, or statistics found.
        main_topics: List of main topics or themes covered.

    Returns:
        Confirmation string.
    """
    tool_context.state["extraction_result"] = {
        "document_type": "general",
        "extracted_data": {
            "document_title": document_title,
            "summary": summary,
            "key_entities": key_entities or [],
            "dates_mentioned": dates_mentioned or [],
            "key_figures": key_figures or [],
            "main_topics": main_topics or [],
        },
    }
    return "General extraction saved."
