import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Gemini LLM configuration
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.2
)


# Helper function to convert Gemini response into a string
def extract_response(response):

    content = response.content

    if isinstance(content, list):
        return "\n".join(
            item.get("text", str(item))
            if isinstance(item, dict)
            else str(item)
            for item in content
        )

    return str(content)


# Agent 1: Resume Analyzer
def resume_analyzer(resume_text):

    prompt = f"""
    You are a Resume Analyzer Agent.

    Analyze the following resume and extract:

    1. Candidate Name
    2. Educational Qualifications
    3. Technical Skills
    4. Work Experience
    5. Projects
    6. Certifications

    Resume:
    {resume_text}

    Present the results clearly using headings.
    Do not assume or invent missing information.
    """

    response = llm.invoke(prompt)

    return extract_response(response)


# Agent 2: Job Matcher
def job_matcher(resume_analysis, job_description):

    prompt = f"""
    You are a Job Matching Agent.

    Compare the candidate's resume analysis with the job description.

    Resume Analysis:
    {resume_analysis}

    Job Description:
    {job_description}

    Identify:

    1. Matching technical skills
    2. Missing technical skills
    3. Relevant experience
    4. Areas requiring improvement
    5. Overall suitability for the role

    Clearly classify suitability as:
    Suitable or Not Suitable.

    Return the suitability decision in this exact format:

    Suitability: Suitable

    or

    Suitability: Not Suitable

    Place this decision clearly in the report.

    Explain your decision using evidence from the resume.
    Do not invent qualifications or experience.
    """

    response = llm.invoke(prompt)

    return extract_response(response)


# Agent 3: Application Writer
def application_writer(resume_analysis, job_description):

    prompt = f"""
    You are a Professional Application Writer Agent.

    Based on the candidate's resume and job description,
    generate:

    1. A personalized cover letter.
    2. A professional job application email.
    3. A suitable email subject.

    Resume Analysis:
    {resume_analysis}

    Job Description:
    {job_description}

    Instructions:
    - Highlight relevant skills and projects.
    - Connect the candidate's experience with job requirements.
    - Maintain a professional tone.
    - Do not invent qualifications or experience.
    - Keep the cover letter concise.
    - Use only information explicitly supported by the resume analysis.
    - Never assume skills based on the candidate's degree or coursework.
    - If a required skill is not mentioned in the resume, do not claim that the candidate possesses it.
    - Use placeholders for missing personal details.
    """

    response = llm.invoke(prompt)

    return extract_response(response)