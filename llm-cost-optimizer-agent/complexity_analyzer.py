def analyze_complexity(query):

    q = query.lower().strip()
    words = q.split()
    word_count = len(words)

    score = 0

    # ---------- HARD TASK SIGNALS ----------
    hard_keywords = [
        "design", "architecture", "build system", "optimize",
        "analyze", "debug", "pipeline", "framework",
        "scalable", "distributed", "system design",
        "build"
    ]

    for word in hard_keywords:
        if word in q:
            score += 3

    # ---------- MEDIUM TASK SIGNALS ----------
    medium_keywords = [
        "explain", "compare", "difference", "example",
        "advantages", "disadvantages", "how does",
        "working", "implementation"
    ]

    for word in medium_keywords:
        if word in q:
            score += 2

    # ---------- SIMPLE TASK SIGNALS ----------
    simple_keywords = [
        "what", "who", "when", "where",
        "define", "meaning", "capital",
        "list", "name"
    ]

    for word in simple_keywords:
        if q.startswith(word):
            score -= 1

    # ---------- QUERY LENGTH SIGNAL ----------
    if word_count > 25:
        score += 3
    elif word_count > 12:
        score += 2
    elif word_count > 6:
        score += 1

    # ---------- MULTI-STEP SIGNAL ----------
    multi_step_words = [
        "steps", "process", "workflow",
        "end-to-end", "strategy", "complete guide"
    ]

    for word in multi_step_words:
        if word in q:
            score += 2

    # ---------- FINAL DECISION ----------
    if score <= 1:
        return "simple"
    elif score <= 4:
        return "medium"
    else:
        return "complex"