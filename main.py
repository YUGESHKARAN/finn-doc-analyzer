from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import asyncio
from fastapi.middleware.cors import CORSMiddleware
from crewai import Crew, Process

# from agents import financial_analyst
# from task import analyze_financial_document

# Import agents
from agents import (
    financial_analyst,
    verifier,
    investment_advisor,
    risk_assessor
)

# Import tasks
from task import (
    analyze_financial_document,
    verification,
    investment_analysis,
    risk_assessment
)

app = FastAPI(title="Financial Document Analyzer")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5143",   # React dev
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
#  Crew Runner (FULL PIPELINE)
def run_crew(query: str, file_path: str):
    """
    Runs the full multi-agent CrewAI pipeline using the uploaded PDF.
    """
    crew = Crew(
        agents=[
            financial_analyst,
            verifier,
            investment_advisor,
            risk_assessor
        ],
        tasks=[
            analyze_financial_document,   # reads PDF
            verification,                 # verifies based on analysis
            investment_analysis,          # investment strategy
            risk_assessment               # downside & risks
        ],
        process=Process.sequential,
        verbose=True,
    )

    result = crew.kickoff(
        inputs={
            "query": query,
            "file_path": file_path
        }
    )

    return result


#  Health Check
@app.get("/")
def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}


# Analyze Financial Document Endpoint
@app.post("/analyze")
async def analyze_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights"),
):
    """
    Upload a financial PDF and run full AI-powered analysis.
    """
    print("file name", file.filename)
    print("query", query)

    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"

    try:
        if (file.content_type!='application/pdf'):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are supported"
            )

        # Ensure storage directory exists
        os.makedirs("data", exist_ok=True)

        # Save uploaded PDF
        with open(file_path, "wb") as f:
            f.write(await file.read())

        if not query:
            query = "Analyze this financial document for investment insights"

        # Run CrewAI pipeline
        response = run_crew(
            query=query.strip(),
            file_path=file_path
        )

        return {
            "status": "success",
            "query": query,
            "analysis": str(response),
            "file_processed": file.filename
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error processing financial document: {str(e)}"
        )

    finally:
        # Cleanup uploaded file
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except Exception:
                pass


