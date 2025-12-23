"""
Core explain functionality for humanerrors.

This module provides the main API for explaining Python exceptions.
"""
import sys
from typing import TextIO

from .rules import get_rule, list_supported_errors
from .formatter import Formatter, get_default_formatter
from .utils import get_exception_info


class Explanation:
    """
    Represents an explanation for an exception.
    
    This class holds all the information about an error explanation
    and can be used programmatically without printing.
    """
    
    def __init__(
        self,
        error_type: str,
        message: str,
        summary: str,
        cause: str,
        fix: str,
        traceback_info: dict | None = None,
        is_known: bool = True,
    ):
        """
        Initialize an Explanation.
        
        Args:
            error_type: The type name of the exception.
            message: The original error message.
            summary: Human-readable summary of the error.
            cause: Explanation of what caused the error.
            fix: Suggested fix for the error.
            traceback_info: Optional traceback information.
            is_known: Whether this error has a specific rule.
        """
        self.error_type = error_type
        self.message = message
        self.summary = summary
        self.cause = cause
        self.fix = fix
        self.traceback_info = traceback_info
        self.is_known = is_known
    
    def __repr__(self) -> str:
        return f"Explanation(error_type={self.error_type!r}, summary={self.summary!r})"
    
    def to_dict(self) -> dict:
        """Convert the explanation to a dictionary."""
        return {
            "error_type": self.error_type,
            "message": self.message,
            "summary": self.summary,
            "cause": self.cause,
            "fix": self.fix,
            "traceback_info": self.traceback_info,
            "is_known": self.is_known,
        }


def get_explanation(exception: BaseException) -> Explanation:
    """
    Get an explanation for an exception without printing.
    
    This function analyzes an exception and returns an Explanation object
    containing human-readable information about the error.
    
    Args:
        exception: The exception to explain.
        
    Returns:
        An Explanation object with details about the error.
        
    Example:
        >>> try:
        ...     x = 10 / 0
        ... except Exception as e:
        ...     exp = get_explanation(e)
        ...     print(exp.summary)
        You tried to divide a number by zero.
    """
    # Get exception information
    exc_info = get_exception_info(exception)
    error_type = exc_info["type"]
    message = exc_info["message"]
    traceback_info = exc_info["traceback"]
    
    # Try to find a matching rule
    rule = get_rule(error_type)
    
    if rule:
        summary = rule["summary"]
        
        # Get cause - it can be a callable or a string
        cause_func = rule["cause"]
        if callable(cause_func):
            cause = cause_func(message)
        else:
            cause = str(cause_func)
        
        fix = rule["fix"]
        
        return Explanation(
            error_type=error_type,
            message=message,
            summary=summary,
            cause=cause,
            fix=fix,
            traceback_info=traceback_info,
            is_known=True,
        )
    else:
        # Unknown error - provide generic explanation
        return Explanation(
            error_type=error_type,
            message=message,
            summary=f"An error occurred: {message}",
            cause="This error type doesn't have a specific explanation yet.",
            fix="Check the error message and Python documentation for more details.",
            traceback_info=traceback_info,
            is_known=False,
        )


def explain(
    exception: BaseException,
    *,
    stream: TextIO | None = None,
    show_traceback: bool = True,
    use_color: bool | None = None,
) -> Explanation:
    """
    Explain an exception in human-readable terms and print it.
    
    This is the main API function for humanerrors. It takes an exception,
    generates a human-readable explanation, prints it to the specified
    stream, and returns the Explanation object.
    
    Args:
        exception: The exception to explain.
        stream: Output stream for printing. Defaults to sys.stderr.
        show_traceback: Whether to show file/line information.
        use_color: Whether to use ANSI colors. Auto-detected if None.
        
    Returns:
        An Explanation object with details about the error.
        
    Example:
        >>> try:
        ...     x = 10 / 0
        ... except Exception as e:
        ...     explain(e)
        ❌ ZeroDivisionError
        👉 You tried to divide a number by zero.
        📌 You tried to divide a number by zero, which is mathematically undefined.
        ✔ Fix: Check that the denominator is not zero before dividing.
    """
    # Get the explanation
    explanation = get_explanation(exception)
    
    # Create formatter
    formatter = Formatter(use_color=use_color, stream=stream or sys.stderr)
    
    # Format the output
    if explanation.is_known:
        formatted = formatter.format_explanation(
            error_type=explanation.error_type,
            summary=explanation.summary,
            cause=explanation.cause,
            fix=explanation.fix,
            traceback_info=explanation.traceback_info,
            show_traceback=show_traceback,
        )
    else:
        formatted = formatter.format_unknown_error(
            error_type=explanation.error_type,
            message=explanation.message,
        )
    
    # Print to stream
    formatter.print_explanation(formatted)
    
    return explanation


def supported_errors() -> list[str]:
    """
    Get a list of all error types that have specific explanations.
    
    Returns:
        List of exception type names.
    """
    return list_supported_errors()
