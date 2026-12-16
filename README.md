# Clinic Appointment No-Show Analyzer

## Project Overview
The Clinic Appointment No-Show Analyzer is a Python-based application that analyzes clinic appointment data to identify patterns associated with missed appointments.

It uses Pandas for data analysis and Groq AI to generate insights, appointment reminder SMS messages, and operational suggestions.

## Technologies Used
- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- Groq API

## Features
- Upload appointment data through CSV.
- Validate required CSV columns.
- Preview appointment records.
- Calculate overall no-show rates.
- Analyze no-show rates by weekday, time slot, booking lead time, and SMS status.
- Visualize weekday and time-slot patterns using a heatmap.
- Generate AI-powered summaries and operational suggestions.
- Generate three SMS reminders under 160 characters.

## Dataset
The project uses 200 synthetic appointment records.

Required columns:
- appointment_id
- department
- weekday
- time_slot
- days_booked_ahead
- sms_sent
- no_show

## AI Workflow
1. Upload and validate the CSV file.
2. Use Pandas to calculate appointment statistics.
3. Send aggregated statistics to Groq AI.
4. Generate no-show pattern summaries, SMS reminders, and operational suggestions.

**Groq model:** `openai/gpt-oss-120b`

## Prompt Improvement
The prompt was improved to explicitly request exactly three SMS reminders, each under 160 characters, without medical or patient-specific information.

Retesting generated three reminders with character counts of 107, 120, and 117.

## Responsible AI
- Uses synthetic, non-identifying appointment data.
- Sends aggregated statistics to the AI model.
- Does not provide medical advice.
- Does not include patient health information in AI prompts.
- Keeps the Groq API key outside the source code.

## Testing
See [test-log.md](test-log.md) for test cases and results.

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Add your Groq API key to `.env`:

```env
GROQ_API_KEY=your_api_key
```

Run the application:

```bash
streamlit run app.py
```

## Deployment
Deployment using Streamlit Community Cloud.

**Live Application:** Add your deployed application URL here.

## Author
Student Mini Project – Clinic Appointment No-Show Analyzer
