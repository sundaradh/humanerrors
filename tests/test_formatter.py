"""
Tests for the formatter module.
"""
import io
import pytest
from humanerrors.formatter import (
    Formatter,
    format_explanation,
    format_unknown_error,
    supports_color,
)


class TestFormatter:
    """Tests for the Formatter class."""
    
    def test_formatter_creation(self):
        """Test creating a formatter."""
        formatter = Formatter(use_color=False)
        assert formatter is not None
        assert formatter.use_color is False
    
    def test_format_explanation_basic(self):
        """Test basic explanation formatting."""
        formatter = Formatter(use_color=False)
        
        result = formatter.format_explanation(
            error_type="TestError",
            summary="Test summary",
            cause="Test cause",
            fix="Test fix",
        )
        
        assert "TestError" in result
        assert "Test summary" in result
        assert "Test cause" in result
        assert "Test fix" in result
    
    def test_format_explanation_with_traceback(self):
        """Test explanation formatting with traceback info."""
        formatter = Formatter(use_color=False)
        
        traceback_info = {
            "filename": "test.py",
            "lineno": 42,
            "function": "test_func",
            "source_line": "x = 1 / 0",
        }
        
        result = formatter.format_explanation(
            error_type="TestError",
            summary="Test summary",
            cause="Test cause",
            fix="Test fix",
            traceback_info=traceback_info,
            show_traceback=True,
        )
        
        assert "test.py" in result
        assert "42" in result
        assert "test_func" in result
    
    def test_format_explanation_has_emojis(self):
        """Test that formatted output contains emojis."""
        formatter = Formatter(use_color=False)
        
        result = formatter.format_explanation(
            error_type="TestError",
            summary="Test summary",
            cause="Test cause",
            fix="Test fix",
        )
        
        assert "❌" in result
        assert "👉" in result
        assert "📌" in result
        assert "✔" in result
    
    def test_format_unknown_error(self):
        """Test formatting unknown errors."""
        formatter = Formatter(use_color=False)
        
        result = formatter.format_unknown_error(
            error_type="UnknownError",
            message="Some unknown error occurred",
        )
        
        assert "UnknownError" in result
        assert "Some unknown error occurred" in result
    
    def test_print_explanation(self):
        """Test printing to a stream."""
        stream = io.StringIO()
        formatter = Formatter(use_color=False, stream=stream)
        
        formatter.print_explanation("Test output")
        
        assert stream.getvalue() == "Test output\n"


class TestConvenienceFunctions:
    """Tests for module-level convenience functions."""
    
    def test_format_explanation_function(self):
        """Test the format_explanation convenience function."""
        result = format_explanation(
            error_type="TestError",
            summary="Test summary",
            cause="Test cause",
            fix="Test fix",
        )
        
        assert isinstance(result, str)
        assert "TestError" in result
    
    def test_format_unknown_error_function(self):
        """Test the format_unknown_error convenience function."""
        result = format_unknown_error(
            error_type="UnknownError",
            message="Unknown message",
        )
        
        assert isinstance(result, str)
        assert "UnknownError" in result


class TestColorSupport:
    """Tests for color support detection."""
    
    def test_supports_color_stringio(self):
        """Test that StringIO doesn't support colors."""
        stream = io.StringIO()
        assert supports_color(stream) is False
    
    def test_formatter_respects_use_color_false(self):
        """Test that use_color=False disables colors."""
        formatter = Formatter(use_color=False)
        
        result = formatter.format_explanation(
            error_type="TestError",
            summary="Test",
            cause="Test",
            fix="Test",
        )
        
        # No ANSI escape codes
        assert "\033[" not in result
