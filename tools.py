## Importing libraries and files
import os
from pypdf import PdfReader
from dotenv import load_dotenv
load_dotenv()
from crewai.tools import tool
from crewai_tools import  SerperDevTool
# from crewai_tools.tools.serper_dev_tool import SerperDevTool

## Creating search tool
search_tool = SerperDevTool()

## Creating custom pdf reader tool
class FinancialDocumentTool():
 @staticmethod
 @tool("Read Financial Document")
 def read_financial_document(file_path: str) -> str:
    """
    Reads and extracts text from a financial PDF document.
    """
    print(f"[FinancialDocumentTool] Reading PDF: {file_path}")
    reader = PdfReader(file_path)
    full_report = ""

    for page in reader.pages:
        content = page.extract_text() or ""
        content = "\n".join(line.strip() for line in content.splitlines() if line.strip())
        full_report += content + "\n"

    return full_report

## Creating Investment Analysis Tool
class InvestmentTool:
    @staticmethod
    @tool("Investment Analysis")
    def analyze_investment_tool(financial_document_data: str) -> str:
        """
        Analyzes financial document text for investment-related signals.
        """
        cleaned = " ".join(financial_document_data.split())
        text = cleaned.lower()

        signals = []

        if "revenue" in text:
            signals.append("Revenue presence detected, indicating operating activity")

        if "profit" in text or "net income" in text:
            signals.append("Profitability indicators identified")

        if "growth" in text:
            signals.append("Growth-oriented language suggests expansion strategy")

        if "capital expenditure" in text or "capex" in text:
            signals.append("Capital expenditure points to long-term investment focus")

        if not signals:
            signals.append("No strong investment signals detected from available text")

        return (
            "Investment Analysis Summary:\n"
            + "\n".join(f"- {signal}" for signal in signals)
            + "\n\nRecommendation:\n"
            "- Perform ratio analysis (ROE, ROA, Debt-to-Equity)\n"
            "- Validate trends using multi-period financial data"
        )


## Creating Risk Assessment Tool
class RiskTool:
    @staticmethod
    @tool("Risk Assessment")
    def create_risk_assessment_tool(financial_document_data: str) -> str:
        """
        Assesses financial risks based on detected signals in the document.
        """
        cleaned = " ".join(financial_document_data.split())
        text = cleaned.lower()

        risks = []

        if "debt" in text or "borrowings" in text:
            risks.append("Leverage risk due to debt exposure")

        if "cash flow" in text and "negative" in text:
            risks.append("Liquidity risk from negative cash flows")

        if "interest rate" in text:
            risks.append("Interest rate risk affecting financing costs")

        if "currency" in text or "foreign exchange" in text:
            risks.append("Foreign exchange risk due to multi-currency exposure")

        if "lawsuit" in text or "litigation" in text:
            risks.append("Legal and regulatory risk identified")

        if not risks:
            risks.append("No explicit risk indicators found; implicit market risk remains")

        return (
            "Risk Assessment Report:\n"
            + "\n".join(f"- {risk}" for risk in risks)
            + "\n\nMitigation Suggestions:\n"
            "- Maintain adequate liquidity buffers\n"
            "- Diversify revenue streams\n"
            "- Apply conservative leverage policies\n"
            "- Use hedging where applicable"
        )





