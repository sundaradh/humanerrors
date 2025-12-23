"""
Rule for IndexError.
"""


def _get_cause(message: str) -> str:
    """Analyze the error message to provide context-specific cause."""
    msg_lower = message.lower()
    
    if "list" in msg_lower:
        return "You tried to access an index in a list that is beyond its length."
    elif "tuple" in msg_lower:
        return "You tried to access an index in a tuple that is beyond its length."
    elif "string" in msg_lower:
        return "You tried to access a character in a string at an index that doesn't exist."
    elif "range" in msg_lower:
        return "You tried to access an index that is outside the valid range."
    else:
        return "You tried to access an index that is outside the valid range of the sequence."


RULE = {
    "summary": "You tried to access an index that doesn't exist in a sequence.",
    "cause": _get_cause,
    "fix": "Check the length of your sequence using len() before accessing an index. Remember that indices start at 0, so the last valid index is len(sequence) - 1.",
}
