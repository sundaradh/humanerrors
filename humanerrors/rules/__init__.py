"""
Error rules registry.

This module automatically loads all rule modules and builds a registry
mapping exception names to their corresponding rules.
"""

from . import (
    zerodivision,
    typeerror,
    nameerror,
    keyerror,
    indexerror,
    attributeerror,
    importerror,
    valueerror,
    filenotfound,
)

# Registry mapping exception type names to their rule modules
RULES_REGISTRY = {
    "ZeroDivisionError": zerodivision.RULE,
    "TypeError": typeerror.RULE,
    "NameError": nameerror.RULE,
    "KeyError": keyerror.RULE,
    "IndexError": indexerror.RULE,
    "AttributeError": attributeerror.RULE,
    "ImportError": importerror.RULE,
    "ModuleNotFoundError": importerror.RULE,  # Subclass of ImportError
    "ValueError": valueerror.RULE,
    "FileNotFoundError": filenotfound.RULE,
}


def get_rule(exception_name: str) -> dict | None:
    """
    Get the rule for a given exception type name.
    
    Args:
        exception_name: The name of the exception type (e.g., "ZeroDivisionError")
        
    Returns:
        The rule dictionary if found, None otherwise.
    """
    return RULES_REGISTRY.get(exception_name)


def list_supported_errors() -> list[str]:
    """
    Get a list of all supported error types.
    
    Returns:
        List of exception type names that have rules defined.
    """
    return list(RULES_REGISTRY.keys())


__all__ = ["RULES_REGISTRY", "get_rule", "list_supported_errors"]
