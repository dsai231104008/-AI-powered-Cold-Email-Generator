from langchain_core.prompts import PromptTemplate

email_prompt = PromptTemplate(
    input_variables=["job", "portfolio", "tone"],
    template="""
You are a professional job applicant.

Tone: {tone}

Job Description:
{job}

Relevant Portfolio:
{portfolio}

Write a short, confident, well-structured, and professional cold email for a job application.
"""
)