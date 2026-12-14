# Job Application Multi-Agent System

## Overview

The Job Application Multi-Agent System is a Python-based Generative AI application that automates resume analysis, job matching, and job application content generation using Google's Gemini API and LangGraph.

The system consists of three specialized AI agents that work together through a LangGraph workflow to evaluate a candidate's resume against a given job description.

## Agents

### 1. Resume Analyzer Agent
- Extracts text from PDF resumes.
- Identifies candidate details, educational qualifications, technical skills, work experience, projects, and certifications.
- Presents the extracted information in a structured format.

### 2. Job Matcher Agent
- Compares the resume analysis with the provided job description.
- Identifies matching and missing skills.
- Evaluates relevant experience.
- Suggests areas for improvement.
- Determines the candidate's suitability for the job.

### 3. Application Writer Agent
- Generates a personalized cover letter.
- Creates a professional job application email.
- Suggests an appropriate email subject.
- Uses the resume analysis and job description to generate application content.

## LangGraph Workflow

The three agents are coordinated using LangGraph's StateGraph.

```text
             START
               |
               v
        Resume Analyzer
               |
               v
          Job Matcher
               |
               v
       Suitability Check
               |
          +----+----+
          |         |
       Suitable  Not Suitable
          |         |
          v         v
   Application     END
      Writer
          |
          v
         END
```

- **StateGraph:** Defines the overall workflow.
- **Shared State:** Passes information between agents.
- **Nodes:** Represent individual agent operations.
- **Edges:** Define the execution sequence.
- **Conditional Edges:** Control the workflow based on the job matching result.

## Resume Input

The application provides two resume input options:

1. **Default Resume:** Processes the sample `resume.pdf` included in the project.
2. **Custom Resume:** Allows users to provide the file path of their own PDF resume.

## Technologies Used

- Python
- Google Gemini API
- LangChain Google GenAI
- LangGraph
- PyPDF
- python-dotenv

## Project Structure

```text
Job_Application_Agent/
│
├── main.py
├── agents.py
├── graph.py
├── requirements.txt
└── resume.pdf
```

- `main.py` – Handles user input, PDF extraction, and workflow execution.
- `agents.py` – Implements the three specialized AI agents using Gemini.
- `graph.py` – Defines the LangGraph workflow and conditional routing.
- `requirements.txt` – Contains project dependencies.
- `resume.pdf` – Sample resume used as the default input.

## Output

The application generates:

- Structured Resume Analysis
- Job Matching Report
- Candidate Suitability Result
- Personalized Cover Letter
- Professional Job Application Email

## Key Concepts

- Generative AI
- Large Language Models
- AI Agents
- Prompt Engineering
- LangGraph StateGraph
- Multi-Agent Workflow
- Shared State Management
- Conditional Routing
