"""
Rule for KeyError.
"""
import re


def _get_cause(message: str) -> str:
    """Analyze the error message to provide context-specific cause."""
    # KeyError message is usually just the key that was not found
    # The key is typically repr'd in the message
    key = message.strip()
    if key:
        return f"You tried to access the key {key} in a dictionary, but this key does not exist."
    
    return "You tried to access a key in a dictionary that does not exist."


RULE = {
    "summary": "You tried to access a dictionary key that doesn't exist.",
    "cause": _get_cause,
    "fix": "Use the .get() method with a default value (e.g., my_dict.get('key', default_value)), or check if the key exists using 'if key in my_dict:' before accessing it.",
}
