# Gemini Multimodal Document Agent

An enterprise document intelligence API built with Google ADK and Gemini 2.5 Flash. Upload a PDF, image, or text file and get back structured JSON — vendor names, invoice totals, contract parties, obligations, and more.

## What it does

- **Invoices** — extracts vendor, invoice number, dates, line items, totals, tax, payment terms
- **Contracts** — extracts parties, effective/expiration dates, obligations, termination conditions, governing law
- **Images and scanned docs** — reads visible text and extracts key entities, dates, and figures
- **Plain text / markdown** — summarizes and extracts structured metadata

The agent uses Google ADK to orchestrate tool calling: it identifies the document type, then calls the appropriate extraction tool with every field it can find.

## Prerequisites

- Python 3.10+
- A [Google AI Studio](https://aistudio.google.com/app/apikey) API key
- Docker (for containerized deployment)

## Quickstart

**1. Clone and set up environment**

```bash
git clone <repo-url>
cd gemini-multimodal-document-agent
cp .env.example .env
```

Edit `.env` and add your API key:

```
GOOGLE_API_KEY=your_key_here
```

**2. Install dependencies**

```bash
pip install -r requirements.txt
```

**3. Run the server**

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API is now available at `http://localhost:8000`.

**4. Analyze a document**

```bash
curl -X POST http://localhost:8000/analyze \
  -F "file=@sample_docs/sample_invoice.txt;type=text/plain"
```

## API reference

### `GET /health`

Returns `{"status": "ok"}` when the server is running.

### `POST /analyze`

Accepts a file upload and returns structured extraction results.

**Supported file types:**

| MIME type | Description |
|---|---|
| `application/pdf` | PDF documents |
| `image/jpeg`, `image/png`, `image/webp` | Images and scanned documents |
| `text/plain`, `text/markdown` | Plain text files |

**Request:** `multipart/form-data` with a `file` field.

**Response:**

```json
{
  "document_type": "invoice",
  "filename": "acme_invoice.pdf",
  "extracted_data": {
    "vendor_name": "Acme Solutions Ltd.",
    "invoice_number": "INV-2026-0042",
    "invoice_date": "May 5, 2026",
    "due_date": "June 4, 2026",
    "total_amount": "$6,032.00",
    "currency": "USD",
    "line_items": [
      "API Integration Services | 1 | $2,500.00 | $2,500.00"
    ],
    "payment_terms": "Net 30"
  },
  "summary": "Invoice #INV-2026-0042 from Acme Solutions Ltd. for USD $6,032.00.",
  "processing_notes": null
}
```

**Limits:** Maximum file size is 20 MB.

## Run with Docker

```bash
docker compose up --build
```

The API will be available at `http://localhost:8000`.

## Project structure

```
app/
  agent.py    — ADK Agent definition and runner
  tools.py    — Extraction tools (invoice, contract, general)
  schemas.py  — Pydantic response models
  main.py     — FastAPI app
sample_docs/  — Sample files for testing
Dockerfile
docker-compose.yml
requirements.txt
```

## Deploying to Vultr

1. Create a Vultr Cloud Compute instance (Ubuntu 24.04, 1 vCPU / 1GB RAM minimum)
2. SSH in and install Docker:
   ```bash
   curl -fsSL https://get.docker.com | sh
   ```
3. Copy the project files to the instance (or clone from your repo)
4. Create your `.env` file with `GOOGLE_API_KEY`
5. Run:
   ```bash
   docker compose up -d
   ```

The agent will be accessible on port 8000. Point a reverse proxy (nginx) or firewall rule at it as needed.
