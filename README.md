# cooking-reminder-agent
This is the cooking reminder agent , which reminds the peoples before cooking

# Cooking Reminder Agent

An automated cooking schedule reminder system for an 8-member shared accommodation.

## Project Objective

The application reads cooking assignments from a Word document and identifies members who are responsible for cooking.

It sends reminders through WhatsApp and automated voice calls to help members remember their cooking responsibilities.

## Planned Features

- Read cooking assignments from Word documents.
- Identify tomorrow's assigned members.
- Support morning and evening cooking schedules.
- Send WhatsApp reminders.
- Make automated voice calls.
- Prevent duplicate reminders.
- Maintain logs of reminder delivery.

## Technology Stack

- Python
- LangChain and LangGraph
- Groq LLM
- SQLite
- WhatsApp Business Cloud API
- Voice calling API
- Pytest

## Project Structure

```text
cooking-reminder-agent/
├── src/
│   └── cooking_agent/
│       ├── document/
│       ├── schedule/
│       ├── agent/
│       ├── notifications/
│       ├── services/
│       └── config/
├── tests/
│   ├── unit/
│   └── integration/
├── data/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd cooking-reminder-agent
```

### 2. Create a virtual environment

```bash
py -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Copy `.env.example` to `.env` and configure the required credentials.

### 6. Run the application

```bash
python main.py
```

## Testing

Run automated tests using:

```bash
python -m pytest
```

## Development Workflow

- `main` – Stable application code.
- `developer-1` – Document and schedule processing.
- `developer-2` – AI agent development.
- `developer-3` – WhatsApp and voice integrations.

Changes should be reviewed before merging into `main`.
