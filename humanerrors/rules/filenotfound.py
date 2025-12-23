"""
Rule for FileNotFoundError.
"""
import re


def _get_cause(message: str) -> str:
    """Analyze the error message to provide context-specific cause."""
    # Try to extract the filename from the message
    match = re.search(r"\[Errno 2\] No such file or directory: '(.+)'", message)
    if match:
        filename = match.group(1)
        return f"Python could not find the file or directory '{filename}'."
    
    match = re.search(r"'(.+)'", message)
    if match:
        filename = match.group(1)
        return f"Python could not find the file or directory '{filename}'."
    
    return "Python could not find the specified file or directory."


RULE = {
    "summary": "The file or directory you're trying to access doesn't exist.",
    "cause": _get_cause,
    "fix": "Check that the file path is correct. Use os.path.exists() to verify the file exists before accessing it. Make sure you're in the correct working directory (use os.getcwd() to check).",
}
