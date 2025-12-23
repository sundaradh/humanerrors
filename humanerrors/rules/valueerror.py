"""
Rule for ValueError.
"""
import re


def _get_cause(message: str) -> str:
    """Analyze the error message to provide context-specific cause."""
    msg_lower = message.lower()
    
    if "invalid literal for int()" in msg_lower:
        return "You tried to convert a string to an integer, but the string doesn't represent a valid number."
    elif "could not convert string to float" in msg_lower:
        return "You tried to convert a string to a float, but the string doesn't represent a valid number."
    elif "not enough values to unpack" in msg_lower:
        return "You tried to unpack more values than are available in the sequence."
    elif "too many values to unpack" in msg_lower:
        return "You tried to unpack fewer values than exist in the sequence."
    elif "is not in list" in msg_lower:
        return "You tried to find an item in a list using .index() or .remove(), but the item doesn't exist."
    elif "math domain error" in msg_lower:
        return "A mathematical function received an invalid input (e.g., square root of a negative number)."
    elif "substring not found" in msg_lower:
        return "You tried to find a substring using .index(), but it doesn't exist in the string."
    elif "invalid" in msg_lower:
        return f"An invalid value was provided: {message}"
    else:
        return f"A function received a value of the right type but inappropriate value: {message}"


RULE = {
    "summary": "You passed an invalid value to a function.",
    "cause": _get_cause,
    "fix": "Check that the value you're passing is valid for the operation. Validate user input before processing. Use try-except to handle potential invalid values.",
}
