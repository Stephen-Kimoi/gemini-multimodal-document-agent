import asyncio
import uuid

from google.adk import Agent
from google.adk.runners import InMemoryRunner
from google.adk.tools.tool_context import ToolContext
from google.genai import types

from app.tools import save_invoice_extraction, save_contract_extraction, save_general_extraction

INSTRUCTION = """
You are an enterprise document intelligence agent. Your job is to analyze uploaded documents
and extract all relevant structured data from them.

When you receive a document, follow these steps:
1. Identify the document type: invoice, contract, or general (includes images and plain text).
2. Read the document carefully and extract every relevant field.
3. Call exactly ONE of the following tools with the extracted data:
   - save_invoice_extraction() — for invoices, bills, purchase orders, receipts
   - save_contract_extraction() — for contracts, agreements, NDAs, MOUs, legal documents
   - save_general_extraction() — for everything else: reports, images, memos, plain text

Rules:
- Extract ALL fields you can find. If a field is missing from the document, pass null.
- For line_items in invoices, extract each line as: {"description": ..., "quantity": ..., "unit_price": ..., "total": ...}
- For scanned images or photos of documents, read all visible text before extracting.
- Always call one of the save tools — never respond without calling a tool.
- Be precise with amounts, dates, and names. Do not infer or guess missing values.
"""

APP_NAME = "document_agent"


def create_runner() -> InMemoryRunner:
    agent = Agent(
        model="gemini-2.5-flash",
        name="document_agent",
        description="Extracts structured data from enterprise documents including invoices, contracts, images, and text files.",
        instruction=INSTRUCTION,
        tools=[
            save_invoice_extraction,
            save_contract_extraction,
            save_general_extraction,
        ],
    )
    return InMemoryRunner(agent=agent, app_name=APP_NAME)


async def analyze_document(
    runner: InMemoryRunner,
    file_bytes: bytes,
    mime_type: str,
    filename: str,
) -> dict:
    user_id = "api_user"
    session_id = str(uuid.uuid4())

    await runner.session_service.create_session(
        app_name=APP_NAME, user_id=user_id, session_id=session_id
    )

    prompt = (
        f"Analyze this document (filename: {filename}) and extract all structured data. "
        "Call the appropriate save tool with every field you can extract."
    )

    content = types.Content(
        role="user",
        parts=[
            types.Part.from_bytes(data=file_bytes, mime_type=mime_type),
            types.Part.from_text(text=prompt),
        ],
    )

    async for _ in runner.run_async(
        user_id=user_id,
        session_id=session_id,
        new_message=content,
    ):
        pass

    session = await runner.session_service.get_session(
        app_name=APP_NAME, user_id=user_id, session_id=session_id
    )

    result = session.state.get("extraction_result")
    if not result:
        return {
            "document_type": "unknown",
            "extracted_data": {},
            "summary": "The agent could not extract structured data from this document.",
        }

    return result
