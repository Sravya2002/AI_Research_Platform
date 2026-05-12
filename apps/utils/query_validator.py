import re


def is_valid_query(query):

    query = query.strip()

    # Too short
    if len(query) < 3:
        return False

    # Random characters only
    if re.fullmatch(
        r"[^a-zA-Z0-9]+",
        query
    ):
        return False

    # No meaningful words
    words = query.split()

    meaningful_words = [
        word for word in words
        if len(word) > 2
    ]

    if len(meaningful_words) == 0:
        return False

    return True