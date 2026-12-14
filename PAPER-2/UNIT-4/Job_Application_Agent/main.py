import os
from dotenv import load_dotenv
from pypdf import PdfReader

from graph import job_application_graph

load_dotenv()


# Extract text from resume PDF
def extract_resume(resume_path):

    if not os.path.exists(resume_path):
        raise FileNotFoundError(f"Resume file not found: {resume_path}")

    reader = PdfReader(resume_path)

    resume_text = ""

    for page in reader.pages:
        resume_text += page.extract_text() or ""

    if not resume_text.strip():
        raise ValueError("No readable text found in the resume PDF.")

    return resume_text


# Main execution
def run_job_application():

    if not os.getenv("GEMINI_API_KEY"):
        raise ValueError("GEMINI_API_KEY not found in .env file!")

    print("\n===== JOB APPLICATION MULTI-AGENT SYSTEM =====")

    # Step 1: Select resume
    print("\nResume Selection:")
    print("1. Use the default resume (resume.pdf)")
    print("2. Provide your own resume PDF path")

    choice = input("\nEnter your choice (1 or 2): ").strip()

    if choice == "1":
        resume_path = "resume.pdf"

    elif choice == "2":
        resume_path = input("\nEnter your resume PDF path: ").strip().strip('"')

    else:
        print("Invalid choice. Please select 1 or 2.")
        return

    # Step 2: Extract resume
    print("\nExtracting resume...")

    try:
        resume_text = extract_resume(resume_path)

    except (FileNotFoundError, ValueError) as error:
        print(f"\nError: {error}")
        return

    print("Resume extracted successfully!")

    # Step 3: Get job description
    job_description = input("\nPaste Job Description:\n").strip()

    if not job_description:
        print("Job description cannot be empty.")
        return

    # Step 4: Initialize LangGraph state
    initial_state = {
        "resume_text": resume_text,
        "job_description": job_description,
        "resume_analysis": "",
        "match_result": "",
        "application_draft": ""
    }

    # Step 5: Execute LangGraph workflow
    print("\nStarting LangGraph workflow...\n")

    result = job_application_graph.invoke(initial_state)

    # Step 6: Display results
    print("\n========== RESUME ANALYSIS ==========\n")
    print(result["resume_analysis"])

    print("\n========== JOB MATCH ANALYSIS ==========\n")
    print(result["match_result"])

    if result["application_draft"]:

        print("\n========== APPLICATION DRAFT ==========\n")
        print(result["application_draft"])

    else:

        print("\nCandidate was not classified as suitable.")
        print("Application documents were not generated.")


if __name__ == "__main__":
    run_job_application()