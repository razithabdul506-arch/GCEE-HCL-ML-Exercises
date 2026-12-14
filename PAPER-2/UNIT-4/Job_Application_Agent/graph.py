from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from agents import (
    resume_analyzer,
    job_matcher,
    application_writer
)


# =====================================================
# 1. DEFINE THE SHARED STATE
# =====================================================

class JobApplicationState(TypedDict):
    resume_text: str
    job_description: str
    resume_analysis: str
    match_result: str
    application_draft: str


# =====================================================
# 2. RESUME ANALYZER NODE
# =====================================================

def resume_analyzer_node(state: JobApplicationState):

    result = resume_analyzer(state["resume_text"])

    return {
        "resume_analysis": result
    }


# =====================================================
# 3. JOB MATCHER NODE
# =====================================================

def job_matcher_node(state: JobApplicationState):

    result = job_matcher(
        state["resume_analysis"],
        state["job_description"]
    )

    return {
        "match_result": result
    }


# =====================================================
# 4. APPLICATION WRITER NODE
# =====================================================

def application_writer_node(state: JobApplicationState):

    result = application_writer(
        state["resume_analysis"],
        state["job_description"]
    )

    return {
        "application_draft": result
    }


# =====================================================
# 5. CONDITIONAL ROUTING
# =====================================================

def suitability_check(state: JobApplicationState):

    result = state["match_result"]

    # Convert list responses into strings if necessary
    if isinstance(result, list):
        result = "\n".join(str(item) for item in result)

    result = result.lower()

    if "suitability: not suitable" in result:
        return "not_suitable"

    if "suitability: suitable" in result:
        return "suitable"

    # If the decision is unclear, do not generate
    # application documents automatically
    print("Warning: Suitability decision not found.")
    return "not_suitable"


# =====================================================
# 6. BUILD THE LANGGRAPH WORKFLOW
# =====================================================

workflow = StateGraph(JobApplicationState)

# Register the three agent nodes
workflow.add_node("resume_analyzer", resume_analyzer_node)

workflow.add_node("job_matcher", job_matcher_node)

workflow.add_node("application_writer", application_writer_node)


# Define the workflow connections
workflow.add_edge(START, "resume_analyzer")

workflow.add_edge("resume_analyzer", "job_matcher")


# Conditional routing after job matching
workflow.add_conditional_edges(
    "job_matcher",
    suitability_check,
    {
        "suitable": "application_writer",
        "not_suitable": END
    }
)


# End after generating application documents
workflow.add_edge("application_writer", END)


# =====================================================
# 7. COMPILE THE LANGGRAPH WORKFLOW
# =====================================================

job_application_graph = workflow.compile()