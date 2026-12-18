MEG-DOC – AI Document Intelligence Pipeline

Overview

MEG-DOC is an AI-powered document intelligence application that extracts, analyzes, and summarizes PDF documents using Google Gemini AI.

Features

- PDF document upload
- Automatic text extraction
- AI-powered document summarization
- Important findings and information extraction
- Structured document analysis
- Downloadable analysis report

Technologies Used

- Python
- Streamlit
- Google Gemini API
- PyPDF
- Python-dotenv

How It Works

1. Upload a PDF document.
2. Extract text from the document.
3. Process the content using Google Gemini AI.
4. Display structured analysis and insights.
5. Download the generated analysis report.

Installation

Install the required packages:

pip install streamlit pypdf google-genai python-dotenv

API Configuration

Create a ".env" file in the main project folder and add:

GEMINI_API_KEY=your_api_key_here

Never upload your actual API key or ".env" file to GitHub.

Run the Application

streamlit run task3_document_intelligence.py

Project Status

Successfully developed and tested.

Author

Kavin

Internship: Megsyra Solutions
