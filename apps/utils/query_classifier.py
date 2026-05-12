def classify_query(query):

    query = query.lower()

    if any(word in query for word in [
        "summary",
        "summarize",
        "short summary"
    ]):
        return "summary"

    elif any(word in query for word in [
        "analyze",
        "research",
        "report",
        "detailed",
        "trends"
    ]):
        return "research"

    else:
        return "simple"