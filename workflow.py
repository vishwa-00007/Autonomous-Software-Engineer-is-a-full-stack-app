
from agents.requirement_agent import analyze_requirement
from agents.uml_agent import generate_usecase
from agents.db_agent import generate_schema
from agents.api_agent import generate_api
from agents.code_agent import generate_backend

def run_workflow(requirement):
    analysis = analyze_requirement(requirement)
    return {
        "requirements": analysis,
        "uml": generate_usecase(requirement, analysis),
        "schema": generate_schema(requirement, analysis),
        "api": generate_api(requirement, analysis),
        "backend": generate_backend(requirement, analysis),
    }
