"""
Rule for NameError.
"""
import re


def _get_cause(message: str) -> str:
    """Analyze the error message to provide context-specific cause."""
    # Try to extract the variable name from the message
    match = re.search(r"name '(\w+)' is not defined", message)
    if match:
        var_name = match.group(1)
        return f"The variable or name '{var_name}' was used before it was defined, or it was misspelled."
    
    return "A variable or name was used that has not been defined in the current scope."


RULE = {
    "summary": "You used a variable or name that doesn't exist.",
    "cause": _get_cause,
    "fix": "Make sure the variable is defined before you use it. Check for typos in the variable name. If it's a function or module, make sure it's imported.",
}
