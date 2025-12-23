"""
Rule for ImportError and ModuleNotFoundError.
"""
import re


def _get_cause(message: str) -> str:
    """Analyze the error message to provide context-specific cause."""
    # Check for ModuleNotFoundError pattern
    match = re.search(r"No module named '([\w\.]+)'", message)
    if match:
        module_name = match.group(1)
        return f"Python could not find the module '{module_name}'. It may not be installed or the name might be misspelled."
    
    # Check for cannot import name pattern
    match = re.search(r"cannot import name '(\w+)' from '([\w\.]+)'", message)
    if match:
        name = match.group(1)
        module = match.group(2)
        return f"The name '{name}' could not be imported from '{module}'. It may not exist in that module or the name is misspelled."
    
    return "A module or name could not be imported. The module might not be installed or the import statement might be incorrect."


RULE = {
    "summary": "You tried to import something that Python couldn't find.",
    "cause": _get_cause,
    "fix": "Install the module using pip (e.g., 'pip install module_name'). Check the spelling of the module/package name. Make sure you're using the correct Python environment.",
}
