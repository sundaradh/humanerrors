"""
Rule for ZeroDivisionError.
"""


def _get_cause(message: str) -> str:
    """Analyze the error message to provide context-specific cause."""
    if "integer division or modulo" in message.lower():
        return "You tried to perform integer division or modulo operation with zero as the divisor."
    elif "float division" in message.lower():
        return "You tried to divide a floating-point number by zero."
    else:
        return "You tried to divide a number by zero, which is mathematically undefined."


RULE = {
    "summary": "You tried to divide a number by zero.",
    "cause": _get_cause,
    "fix": "Check that the denominator is not zero before dividing. Use an if statement or try-except block to handle this case.",
}
