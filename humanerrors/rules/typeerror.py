"""
Rule for TypeError.
"""


def _get_cause(message: str) -> str:
    """Analyze the error message to provide context-specific cause."""
    msg_lower = message.lower()
    
    if "unsupported operand type" in msg_lower:
        return "You tried to use an operator with incompatible types (e.g., adding a string and an integer)."
    elif "can only concatenate" in msg_lower:
        return "You tried to concatenate incompatible types. For example, you cannot directly join a string with a number."
    elif "not callable" in msg_lower:
        return "You tried to call something that is not a function. Perhaps you used parentheses on a variable that is not callable."
    elif "argument" in msg_lower and "required" in msg_lower:
        return "A function was called with the wrong number of arguments."
    elif "not subscriptable" in msg_lower:
        return "You tried to use square brackets [] on something that doesn't support indexing."
    elif "not iterable" in msg_lower:
        return "You tried to iterate over something that cannot be looped through (e.g., an integer or None)."
    elif "unhashable type" in msg_lower:
        return "You tried to use a mutable object (like a list or dict) as a dictionary key or in a set."
    elif "missing" in msg_lower and "argument" in msg_lower:
        return "A function was called without providing all required arguments."
    elif "takes" in msg_lower and "argument" in msg_lower:
        return "A function was called with too many or too few arguments."
    else:
        return "An operation or function was applied to an object of inappropriate type."


RULE = {
    "summary": "You used the wrong type for an operation or function.",
    "cause": _get_cause,
    "fix": "Check the types of your variables. Use type() to inspect them, and convert types if needed (e.g., str(), int(), float()).",
}
