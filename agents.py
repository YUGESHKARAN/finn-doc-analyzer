## Importing libraries and files
import os

from crewai import  LLM

# from crewai.agents import Agent
from crewai import Agent
from tools import (
    search_tool,
    FinancialDocumentTool,
    InvestmentTool,
    RiskTool
)
from dotenv import load_dotenv
load_dotenv()
_ = load_dotenv()

# print("GOOGLE_API_KEY loaded:", bool(os.getenv("GOOGLE_API_KEY")))
print("GEMINI_API_KEY loaded:", bool(os.getenv("GEMINI_API_KEY")))

## Loading LLM
llm = LLM(
# model="gemini/gemini-2.0-flash-001",
model="gemini/gemini-2.5-flash-lite",
   
# model="gemini/gemini-3.1-pro-preview",
# model="gemini/gemini-2.5-pro",

temperature=0.7,
api_key=os.getenv("GEMINI_API_KEY")
)

# llm = ChatGroq(model= "llama-3.1-8b-instant")

# Primary Financial Analyst agent  (Central Brain)
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal=(
        "Analyze financial documents and respond accurately to the user's query: {query}. "
        "Use available tools to extract data, assess risks, and derive insights."
    ),
    verbose=True,
    memory=True,
    backstory=(
        "You are a seasoned financial analyst with years of experience interpreting "
        "corporate reports, earnings statements, and investment disclosures. "
        "You rely on evidence from documents and market research before forming conclusions."
    ),
    tools=[
        FinancialDocumentTool.read_financial_document,   # PDF reader
        InvestmentTool.analyze_investment_tool, # Investment signal analysis
        RiskTool.create_risk_assessment_tool,   # Risk assessment
        search_tool                              # External market lookup
    ],
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=True
)


# Investment Advisor (Opinion / Strategy Agent)
investment_advisor = Agent(
    role="Investment Advisor",
    goal=(
        "Provide investment recommendations based on analysis prepared by the financial analyst. "
        "Focus on strategy, asset allocation, and market positioning."
    ),
    verbose=True,
    memory=True,
    backstory=(
        "You specialize in translating analytical insights into investment strategies. "
        "You do not read raw financial documents yourself; instead, you rely on summarized insights."
    ),
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False
)


# Risk Assessor (Downside & Risk Specialist)
risk_assessor = Agent(
    role="Risk Assessment Specialist",
    goal=(
        "Evaluate downside risks, uncertainties, and exposure based on financial insights provided. "
        "Highlight potential threats and suggest mitigation strategies."
    ),
    verbose=True,
    memory=True,
    backstory=(
        "You focus exclusively on identifying and explaining financial, operational, and market risks. "
        "You rely on summarized data rather than raw documents."
    ),
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False
)


# Document Verifier (Lightweight Sanity Checker)
verifier = Agent(
    role="Financial Document Verifier",
    goal=(
        "Verify whether the provided document is financial in nature and suitable for analysis."
    ),
    verbose=True,
    memory=True,
    backstory=(
        "You act as a gatekeeper, ensuring documents resemble financial reports "
        "before deeper analysis is performed."
    ),
    llm=llm,
    max_iter=1,
    max_rpm=1,
    allow_delegation=False
)



