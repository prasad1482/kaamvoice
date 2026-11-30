# KaamVoice

**Speak your work. Grow your business.**

A voice-first business assistant for independent service professionals in India.

Built for the Scaler × Wispr Flow — Build for Bharat Hackathon.

## The Problem

Independent painters, plumbers, electricians, carpenters and small contractors often rely on handwritten notes, manual calculations and informal communication to prepare customer quotations.

These processes can consume productive time, introduce calculation errors and delay customer responses.

KaamVoice aims to simplify this workflow through natural-language voice interaction.

## Our Three Pillars

- **Earn More:** Respond to business opportunities faster with professional quotations.
- **Lose Less:** Reduce calculation errors and protect expected profits.
- **Save Productive Time:** Minimize repetitive administrative work.

## Features

- English and Telugu voice input.
- AI-powered structured information extraction.
- Context-aware clarification of missing information.
- Conversational quotation corrections.
- Deterministic financial calculations.
- Editable quotation previews.
- Persistent quotation history.
- Customer-ready PDF generation.
- Mobile-responsive interface.

## System Architecture

Voice Input → Web Speech API → Gemini Extraction → Pydantic Validation → Python Calculation Engine → User Confirmation → SQLite → PDF Generation

The LLM interprets natural-language requirements, while deterministic Python logic performs financial calculations.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | FastAPI, Python |
| Speech Recognition | Web Speech API |
| AI | Google Gemini |
| Validation | Pydantic |
| Database | SQLite, SQLAlchemy |
| PDF Generation | ReportLab |
| Testing | Pytest |
| Containerization | Docker Compose |

## Getting Started

### Prerequisites

- Docker and Docker Compose
- Google Chrome recommended for voice recognition

### Run the application

```bash
docker compose up --build
```

Open http://localhost:8000.

The application starts without API credentials.

### Enable AI extraction

Copy `.env.example` to `.env` in the project root.

Configure the following environment variables:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Restart the application:

```bash
docker compose down
docker compose up -d
```

Never commit real API keys.

## Example Voice Input

"Create a painting quotation for Ravi. Material cost is twenty thousand rupees, labour cost is fifteen thousand rupees, and add ten percent markup."

Expected result:

- Total expenses: INR 35,000
- Expected profit: INR 3,500
- Final quotation: INR 38,500

## API Endpoints

| Method | Endpoint |
|---|---|
| GET | /health |
| POST | /api/extract |
| POST | /api/quotations/preview |
| POST | /api/quotations |
| GET | /api/quotations |
| GET | /api/quotations/{id} |
| GET | /api/quotations/{id}/pdf |

Interactive API documentation is available at http://localhost:8000/docs.

## Testing

The quotation calculation engine includes six automated tests covering normal calculations, decimal precision, zero markup, labour-only services and invalid inputs.

```bash
cd backend
python -m pytest tests/ -v
```

Install the backend requirements before running tests locally.

## Third-Party Dependencies and Risks

- Gemini API: Subject to usage costs, rate limits and temporary availability issues.
- Web Speech API: Recognition accuracy and availability vary across browsers, devices and languages.
- Browser speech synthesis: Regional-language voice availability varies by device.

User review and confirmation help mitigate speech recognition and extraction errors.

## Current Limitations

- Single-user prototype without authentication.
- Telugu speech recognition accuracy requires improvement.
- Taxes and discounts are not currently supported.
- PDF rendering primarily supports English text.
- Customer demand and willingness to pay remain unvalidated.

## Future Roadmap

- Voice-based invoicing.
- Customer follow-up reminders.
- Payment tracking.
- Material and labour estimation.
- Additional Indian languages.
- Business performance insights.
- Secure multi-user accounts.

## Hackathon Theme

Livelihoods and Small Business.

KaamVoice is designed to make digital business tools more accessible to independent service professionals through voice-first interaction.