# Medical Simple Agent

A lightweight Streamlit medical-information assistant: ask a health question and get structured general information, red-flag guidance on when to seek urgent care, and a clear disclaimer. Built as a simple, dependency-light starting point for a medical agent.

**▶ Try it:** https://nexoraailabs.netlify.app/demos/medical-simple-agent/

Built by [Shahab Ullah Khattak](https://github.com/shahabk10) · [Nexora AI](https://nexoraailabs.netlify.app/)

## Features

- Simple chat-style Streamlit interface
- Structured general health information responses
- Red-flag / seek-urgent-care guidance
- Core logic isolated in `src/medical_agent.py` with unit tests

## Tech stack

- Python 3.10+
- Streamlit (web UI)
- See `requirements.txt` for the full dependency list

## Run locally

```bash
git clone https://github.com/shahabk10/medical-simple-agent.git
cd medical-simple-agent
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Project structure

```
medical-simple-agent/
├── app.py
├── requirements.txt
├── src/
│   └── __init__.py
├── tests/
│   └── test_smoke.py
├── .gitignore
└── README.md
```

## Tests

```bash
pip install pytest
pytest -q
```

> **Disclaimer:** General information only — not medical advice, diagnosis or treatment. Always consult a qualified healthcare professional, and seek emergency care for urgent symptoms.

## Author

Shahab Ullah Khattak — AI Engineer, Islamabad, Pakistan · [GitHub](https://github.com/shahabk10) · [Nexora AI](https://nexoraailabs.netlify.app/)
