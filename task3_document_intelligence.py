import streamlit as st
from pypdf import PdfReader
from google import genai
from dotenv import load_dotenv
import os
import re
import json

# ---------------- CONFIGURATION ----------------

st.set_page_config(
    page_title="MEG-DOC | Document Intelligence",
    page_icon="📄",
    layout="wide"
)

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = "gemini-3.5-flash-lite"

# ---------------- DESIGN ----------------

st.markdown("""
<style>
.main {
    background-color: #101827;
}
.block-container {
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #312e81, #155e75);
    padding: 30px;
    border-radius: 16px;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 38px;
}
.hero p {
    color: #dbeafe;
    font-size: 16px;
}
div.stButton > button {
    width: 100%;
    border-radius: 9px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>📄 MEG-DOC</h1>
    <p>AI-Powered Document Intelligence Pipeline</p>
</div>
""", unsafe_allow_html=True)

# ---------------- PDF EXTRACTION ----------------

def extract_document(uploaded_file):

    reader = PdfReader(uploaded_file)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "page": page_number,
                "content": text
            })

    return pages


# ---------------- TEXT PREPARATION ----------------

def prepare_text(pages):

    full_text = ""

    for page in pages:
        full_text += (
            f"\nPAGE {page['page']}\n"
            f"{page['content']}\n"
        )

    return full_text


# ---------------- AI DOCUMENT ANALYSIS ----------------

def analyze_document(client, document_text):

    prompt = f"""
You are MEG-DOC, an AI Document Intelligence System.

Analyze the provided document and produce a structured report.

DOCUMENT:
{document_text[:25000]}

Provide the following sections:

1. DOCUMENT OVERVIEW
Explain the main purpose of the document.

2. EXECUTIVE SUMMARY
Give a concise summary of the important information.

3. KEY POINTS
Identify the most important points.

4. IMPORTANT ENTITIES
Extract relevant names, organizations, dates,
locations, and other identifiable information.

5. IMPORTANT FINDINGS
Highlight the major findings or conclusions.

6. ACTION ITEMS
Identify any tasks, recommendations, or next steps
mentioned in the document.

7. CONCLUSION
Give a short overall conclusion.

Use only information from the document.
Do not invent missing information.
Clearly mention when information is unavailable.
Use clear headings and bullet points.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text


# ---------------- SESSION STATE ----------------

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "document_name" not in st.session_state:
    st.session_state.document_name = None

# ---------------- SIDEBAR ----------------

st.sidebar.title("⚙️ Control Panel")

st.sidebar.markdown("### Document Upload")

uploaded_file = st.sidebar.file_uploader(
    "Upload a PDF document",
    type=["pdf"]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "MEG-DOC extracts, summarizes and "
    "analyzes documents using AI."
)

# ---------------- MAIN DASHBOARD ----------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("📑 Document Intelligence")

with col2:
    st.subheader("🤖 AI Analysis Engine")
    st.caption("Powered by Google Gemini")

st.divider()

# ---------------- DOCUMENT PROCESSING ----------------

if uploaded_file is not None:

    if st.session_state.document_name != uploaded_file.name:
        st.session_state.analysis = None
        st.session_state.document_name = uploaded_file.name

    try:

        pages = extract_document(uploaded_file)

        document_text = prepare_text(pages)

        if not document_text.strip():
            st.error(
                "No readable text found in this PDF. "
                "Please upload a text-based PDF."
            )
            st.stop()

        st.success("Document uploaded successfully!")

        metric1, metric2, metric3 = st.columns(3)

        metric1.metric(
            "Total Pages",
            len(pages)
        )

        metric2.metric(
            "Characters Extracted",
            f"{len(document_text):,}"
        )

        metric3.metric(
            "Document Size",
            f"{uploaded_file.size / 1024:.1f} KB"
        )

        with st.expander("📖 Preview Extracted Text"):

            st.text_area(
                "Extracted Content",
                document_text[:10000],
                height=250
            )

        st.divider()

        st.subheader("🧠 Generate Document Insights")

        if st.button("🚀 Analyze Document"):

            if not API_KEY:
                st.error(
                    "Gemini API key not found. "
                    "Please check your .env file."
                )

            else:

                try:

                    with st.spinner(
                        "AI is analyzing your document..."
                    ):

                        client = genai.Client(
                            api_key=API_KEY
                        )

                        analysis = analyze_document(
                            client,
                            document_text
                        )

                        st.session_state.analysis = analysis

                    st.success(
                        "Document analysis completed!"
                    )

                except Exception as error:
                    st.error(
                        f"Analysis failed: {error}"
                    )

        # ---------------- DISPLAY RESULTS ----------------

        if st.session_state.analysis:

            st.markdown("---")

            st.subheader("📊 Document Intelligence Report")

            st.markdown(
                st.session_state.analysis
            )

            report = f"""
MEG-DOC - DOCUMENT INTELLIGENCE REPORT

Document: {uploaded_file.name}

Total Pages: {len(pages)}

{st.session_state.analysis}
"""

            st.download_button(
                label="⬇️ Download Analysis Report",
                data=report,
                file_name="MEG_DOC_Analysis_Report.txt",
                mime="text/plain"
            )

    except Exception as error:

        st.error(
            f"Unable to process document: {error}"
        )

else:

    st.info(
        "👈 Upload a PDF document using the sidebar "
        "to begin document analysis."
    )

    st.markdown("""
    ### What MEG-DOC can do

    - Extract information from PDF documents
    - Generate executive summaries
    - Identify important entities
    - Discover key findings
    - Generate structured intelligence reports
    """)

# ---------------- FOOTER ----------------

st.markdown("---")

st.caption(
    "MEG-DOC | MEGSYRA AI Internship | "
    "Python • Streamlit • PyPDF • Google Gemini"
)