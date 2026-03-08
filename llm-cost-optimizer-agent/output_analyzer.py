def analyze_output_expectation(query):

    query_lower = query.lower()
    words = len(query.split())

    cheap_keywords = [
        "what is", "define", "meaning", "who is",
        "when", "where", "capital"
    ]

    medium_keywords = [
        "explain", "compare", "difference",
        "example", "advantages", "disadvantages",
        "working", "how does", "write"
    ]

    hard_keywords = [
        "design", "architecture", "build system",
        "optimize", "strategy", "analyze",
        "complete guide", "step by step"
    ]

    # detect hard output expectation
    for word in hard_keywords:
        if word in query_lower:
            return "hard"

    # detect medium output expectation
    for word in medium_keywords:
        if word in query_lower:
            return "medium"

    # detect cheap output expectation
    for word in cheap_keywords:
        if word in query_lower:
            return "cheap"

    # fallback rule using query length
    if words < 8:
        return "cheap"
    elif words < 20:
        return "medium"
    else:
        return "hard"