"""
Rule for AttributeError.
"""
import re


def _get_cause(message: str) -> str:
    """Analyze the error message to provide context-specific cause."""
    # Try to extract type and attribute from the message
    match = re.search(r"'(\w+)' object has no attribute '(\w+)'", message)
    if match:
        obj_type = match.group(1)
        attr_name = match.group(2)
        return f"The object of type '{obj_type}' does not have an attribute or method named '{attr_name}'."
    
    match = re.search(r"module '(\w+)' has no attribute '(\w+)'", message)
    if match:
        module_name = match.group(1)
        attr_name = match.group(2)
        return f"The module '{module_name}' does not have an attribute or function named '{attr_name}'."
    
    if "NoneType" in message:
        return "You tried to access an attribute on a None value. A variable that you expected to contain an object is actually None."
    
    return "You tried to access an attribute or method that does not exist on this object."


RULE = {
    "summary": "You tried to access an attribute or method that doesn't exist.",
    "cause": _get_cause,
    "fix": "Check the spelling of the attribute name. Use dir(object) to see available attributes. If the object is None, make sure it was properly initialized.",
}
