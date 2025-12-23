"""
Output formatter for humanerrors.

Handles the formatting and display of error explanations.
"""
import sys
from typing import TextIO


# ANSI color codes for terminal output
class Colors:
    """ANSI color codes for terminal styling."""
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    BOLD = "\033[1m"
    RESET = "\033[0m"


def supports_color(stream: TextIO = None) -> bool:
    """
    Check if the output stream supports ANSI colors.
    
    Args:
        stream: The output stream to check. Defaults to sys.stderr.
        
    Returns:
        True if colors are supported, False otherwise.
    """
    if stream is None:
        stream = sys.stderr
    
    # Check if stream is a TTY
    if not hasattr(stream, "isatty"):
        return False
    
    if not stream.isatty():
        return False
    
    # On Windows, check for ANSI support
    if sys.platform == "win32":
        try:
            import os
            return os.environ.get("TERM") or os.environ.get("WT_SESSION")
        except Exception:
            return False
    
    return True


class Formatter:
    """Formats error explanations for display."""
    
    def __init__(self, use_color: bool | None = None, stream: TextIO = None):
        """
        Initialize the formatter.
        
        Args:
            use_color: Whether to use ANSI colors. Auto-detected if None.
            stream: Output stream. Defaults to sys.stderr.
        """
        self.stream = stream or sys.stderr
        self.use_color = use_color if use_color is not None else supports_color(self.stream)
    
    def _colorize(self, text: str, color: str) -> str:
        """Apply color to text if colors are enabled."""
        if self.use_color:
            return f"{color}{text}{Colors.RESET}"
        return text
    
    def format_explanation(
        self,
        error_type: str,
        summary: str,
        cause: str,
        fix: str,
        traceback_info: dict | None = None,
        show_traceback: bool = False,
    ) -> str:
        """
        Format an error explanation as a string.
        
        Args:
            error_type: The type of the exception.
            summary: Short human-readable summary.
            cause: Explanation of what caused the error.
            fix: Suggested fix for the error.
            traceback_info: Optional traceback information.
            show_traceback: Whether to include traceback details.
            
        Returns:
            Formatted error explanation string.
        """
        lines = []
        
        # Error type header
        error_header = f"❌ {error_type}"
        lines.append(self._colorize(error_header, Colors.RED + Colors.BOLD))
        
        # Location info if available
        if show_traceback and traceback_info:
            location = f"   📍 {traceback_info['filename']}:{traceback_info['lineno']}"
            if traceback_info.get("function"):
                location += f" in {traceback_info['function']}()"
            lines.append(self._colorize(location, Colors.CYAN))
            
            if traceback_info.get("source_line"):
                source = f"   📝 {traceback_info['source_line']}"
                lines.append(self._colorize(source, Colors.WHITE))
        
        # Summary
        summary_line = f"👉 {summary}"
        lines.append(self._colorize(summary_line, Colors.YELLOW))
        
        # Cause
        cause_line = f"📌 {cause}"
        lines.append(self._colorize(cause_line, Colors.BLUE))
        
        # Fix suggestion
        fix_line = f"✔ Fix: {fix}"
        lines.append(self._colorize(fix_line, Colors.GREEN))
        
        return "\n".join(lines)
    
    def format_unknown_error(self, error_type: str, message: str) -> str:
        """
        Format an unknown error that doesn't have a specific rule.
        
        Args:
            error_type: The type of the exception.
            message: The error message.
            
        Returns:
            Formatted error string.
        """
        lines = []
        
        error_header = f"❌ {error_type}"
        lines.append(self._colorize(error_header, Colors.RED + Colors.BOLD))
        
        summary_line = f"👉 An error occurred: {message}"
        lines.append(self._colorize(summary_line, Colors.YELLOW))
        
        cause_line = "📌 This error type doesn't have a specific explanation yet."
        lines.append(self._colorize(cause_line, Colors.BLUE))
        
        fix_line = "✔ Fix: Check the error message and Python documentation for more details."
        lines.append(self._colorize(fix_line, Colors.GREEN))
        
        return "\n".join(lines)
    
    def print_explanation(self, formatted_text: str) -> None:
        """
        Print the formatted explanation to the output stream.
        
        Args:
            formatted_text: The formatted text to print.
        """
        print(formatted_text, file=self.stream)


# Default formatter instance
_default_formatter = None


def get_default_formatter() -> Formatter:
    """Get or create the default formatter instance."""
    global _default_formatter
    if _default_formatter is None:
        _default_formatter = Formatter()
    return _default_formatter


def format_explanation(
    error_type: str,
    summary: str,
    cause: str,
    fix: str,
    traceback_info: dict | None = None,
    show_traceback: bool = False,
) -> str:
    """
    Format an error explanation using the default formatter.
    
    Convenience function that uses the default formatter.
    """
    return get_default_formatter().format_explanation(
        error_type, summary, cause, fix, traceback_info, show_traceback
    )


def format_unknown_error(error_type: str, message: str) -> str:
    """
    Format an unknown error using the default formatter.
    
    Convenience function that uses the default formatter.
    """
    return get_default_formatter().format_unknown_error(error_type, message)
