## Importing libraries and files
from crewai import Task

# from agents import financial_analyst, verifier 
from agents import (
    financial_analyst,
    investment_advisor,
    risk_assessor,
    verifier
)

# from tools import search_tool, FinancialDocumentTool, InvestmentTool, RiskTool

## Task 1: Financial Document Analysis (READS PDF)
analyze_financial_document = Task(
    description=(
       "Read and analyze the financial document located at `{file_path}` "
        "to answer the user's query: {query}. "
        "Use the document content to extract key financial insights."
    ),
    expected_output=(
        "A structured financial analysis summarizing key observations, "
        "including revenue signals, profitability indicators, and overall financial health."
    ),
    agent=financial_analyst,
    async_execution=False,
)

## Task 2: Document Verification (AFTER READING)
verification = Task(
    description=(
        "Based on the analysis already performed, verify whether the document is truly a financial document. "
        "Confirm if it resembles corporate reports, financial statements, or investment disclosures."
    ),
    expected_output=(
        "A short verification statement confirming whether the document is financial in nature, "
        "along with brief justification."
    ),
    agent=verifier,
    async_execution=False,
)

## Task 3: Investment Analysis
investment_analysis = Task(
    description=(
        "Using the financial analysis results, provide investment insights and strategic recommendations. "
        "Focus on growth opportunities, strengths, and potential investment considerations."
    ),
    expected_output=(
        "Clear investment recommendations supported by reasoning derived from the financial analysis."
    ),
    agent=investment_advisor,
    async_execution=False,
)

## Task 4: Risk Assessment
risk_assessment = Task(
    description=(
        "Assess financial, market, and operational risks based on the analyzed document. "
        "Identify key downside factors and suggest mitigation strategies."
    ),
    expected_output=(
        "A detailed risk assessment outlining major risks, their implications, "
        "and possible mitigation measures."
    ),
    agent=risk_assessor,
    async_execution=False,
) 


