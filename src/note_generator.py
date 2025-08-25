"""Generate SOAP/DAP/Progress notes from structured intake data."""

from __future__ import annotations
import os

SOAP_PROMPT = """Generate a clinical SOAP note from this intake data.
Intake: {intake}

Format:
SUBJECTIVE: Client's presenting complaints in their own words
OBJECTIVE: Observable/measurable findings (PHQ-9 score, mood rating, risk level)
ASSESSMENT: Clinical formulation and diagnosis considerations
PLAN: Treatment recommendations, next steps, homework assigned

Keep each section 2-3 sentences. Do not diagnose. Use clinical language."""

DAP_PROMPT = """Generate a clinical DAP note from this intake data.
Intake: {intake}

Format:
DATA: Factual information reported or observed this session
ASSESSMENT: Clinician's interpretation and formulation
PLAN: Treatment plan, goals, and next session focus"""


def generate_soap(intake: dict, api_key: str | None = None) -> str:
    from langchain_groq import ChatGroq
    llm = ChatGroq(model="llama3-8b-8192", temperature=0.2, max_tokens=500,
                   api_key=api_key or os.getenv("GROQ_API_KEY"))
    response = llm.invoke(SOAP_PROMPT.format(intake=str(intake)))
    return response.content if hasattr(response, "content") else str(response)


def generate_dap(intake: dict, api_key: str | None = None) -> str:
    from langchain_groq import ChatGroq
    llm = ChatGroq(model="llama3-8b-8192", temperature=0.2, max_tokens=400,
                   api_key=api_key or os.getenv("GROQ_API_KEY"))
    response = llm.invoke(DAP_PROMPT.format(intake=str(intake)))
    return response.content if hasattr(response, "content") else str(response)
