from complexity_analyzer import analyze_complexity
from router import select_model
from models import call_model
from cost_tracker import estimate_cost
from gemini_model import call_gemini



def process_query(query):

    complexity = analyze_complexity(query)

    model = select_model(complexity)

    if model == "gemini":
        response = call_gemini(query)
    else:
        response = call_model(model, query)

    cost = estimate_cost(complexity)

    return {
        "response": response,
        "model": model,
        "complexity": complexity,
        "cost": cost
    }