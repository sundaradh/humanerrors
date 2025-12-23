"""
Utility functions for humanerrors.
"""
import traceback
import sys
from typing import Any


def get_exception_info(exception: BaseException) -> dict[str, Any]:
    """
    Extract detailed information from an exception.
    
    Args:
        exception: The exception to analyze.
        
    Returns:
        Dictionary containing exception details.
    """
    exc_type = type(exception).__name__
    exc_message = str(exception)
    
    # Get traceback information
    tb = exception.__traceback__
    tb_info = None
    if tb:
        tb_info = extract_traceback_info(tb)
    
    return {
        "type": exc_type,
        "message": exc_message,
        "traceback": tb_info,
    }


def extract_traceback_info(tb) -> dict[str, Any] | None:
    """
    Extract relevant information from a traceback.
    
    Args:
        tb: A traceback object.
        
    Returns:
        Dictionary containing file, line number, and code context.
    """
    if tb is None:
        return None
    
    # Get the last frame (where the error occurred)
    while tb.tb_next:
        tb = tb.tb_next
    
    frame = tb.tb_frame
    lineno = tb.tb_lineno
    filename = frame.f_code.co_filename
    function_name = frame.f_code.co_name
    
    # Try to get the source line
    source_line = None
    try:
        import linecache
        source_line = linecache.getline(filename, lineno).strip()
    except Exception:
        pass
    
    return {
        "filename": filename,
        "lineno": lineno,
        "function": function_name,
        "source_line": source_line,
    }


def format_traceback(exception: BaseException) -> str:
    """
    Format the traceback of an exception as a string.
    
    Args:
        exception: The exception to format.
        
    Returns:
        Formatted traceback string.
    """
    return "".join(traceback.format_exception(type(exception), exception, exception.__traceback__))


def safe_str(value: Any) -> str:
    """
    Safely convert a value to string, handling encoding issues.
    
    Args:
        value: Any value to convert.
        
    Returns:
        String representation of the value.
    """
    try:
        return str(value)
    except Exception:
        return repr(value)
