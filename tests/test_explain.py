"""
Tests for the explain functionality.
"""
import io
import pytest
from humanerrors import explain, get_explanation
from humanerrors.explain import Explanation, supported_errors


class TestGetExplanation:
    """Tests for the get_explanation function."""
    
    def test_zerodivision_explanation(self):
        """Test explanation for ZeroDivisionError."""
        try:
            x = 1 / 0
        except Exception as e:
            exp = get_explanation(e)
        
        assert isinstance(exp, Explanation)
        assert exp.error_type == "ZeroDivisionError"
        assert exp.is_known is True
        assert "zero" in exp.summary.lower()
        assert exp.fix is not None
    
    def test_nameerror_explanation(self):
        """Test explanation for NameError."""
        try:
            _ = undefined_variable_xyz  # noqa: F821
        except Exception as e:
            exp = get_explanation(e)
        
        assert exp.error_type == "NameError"
        assert exp.is_known is True
        assert "undefined_variable_xyz" in exp.cause
    
    def test_typeerror_explanation(self):
        """Test explanation for TypeError."""
        try:
            _ = "string" + 123
        except Exception as e:
            exp = get_explanation(e)
        
        assert exp.error_type == "TypeError"
        assert exp.is_known is True
    
    def test_keyerror_explanation(self):
        """Test explanation for KeyError."""
        try:
            d = {"a": 1}
            _ = d["nonexistent"]
        except Exception as e:
            exp = get_explanation(e)
        
        assert exp.error_type == "KeyError"
        assert exp.is_known is True
    
    def test_indexerror_explanation(self):
        """Test explanation for IndexError."""
        try:
            lst = [1, 2, 3]
            _ = lst[100]
        except Exception as e:
            exp = get_explanation(e)
        
        assert exp.error_type == "IndexError"
        assert exp.is_known is True
    
    def test_attributeerror_explanation(self):
        """Test explanation for AttributeError."""
        try:
            x = None
            _ = x.something()
        except Exception as e:
            exp = get_explanation(e)
        
        assert exp.error_type == "AttributeError"
        assert exp.is_known is True
    
    def test_valueerror_explanation(self):
        """Test explanation for ValueError."""
        try:
            _ = int("not_a_number")
        except Exception as e:
            exp = get_explanation(e)
        
        assert exp.error_type == "ValueError"
        assert exp.is_known is True
    
    def test_unknown_error_explanation(self):
        """Test explanation for unknown error type."""
        class CustomUnknownError(Exception):
            pass
        
        try:
            raise CustomUnknownError("custom message")
        except Exception as e:
            exp = get_explanation(e)
        
        assert exp.error_type == "CustomUnknownError"
        assert exp.is_known is False
        assert "custom message" in exp.message
    
    def test_explanation_to_dict(self):
        """Test Explanation.to_dict() method."""
        try:
            x = 1 / 0
        except Exception as e:
            exp = get_explanation(e)
        
        d = exp.to_dict()
        assert isinstance(d, dict)
        assert "error_type" in d
        assert "summary" in d
        assert "cause" in d
        assert "fix" in d
        assert "is_known" in d


class TestExplainFunction:
    """Tests for the explain function (with printing)."""
    
    def test_explain_prints_to_stream(self):
        """Test that explain prints to the provided stream."""
        stream = io.StringIO()
        
        try:
            x = 1 / 0
        except Exception as e:
            explain(e, stream=stream, use_color=False)
        
        output = stream.getvalue()
        assert "ZeroDivisionError" in output
        assert "zero" in output.lower()
    
    def test_explain_returns_explanation(self):
        """Test that explain returns an Explanation object."""
        stream = io.StringIO()
        
        try:
            x = 1 / 0
        except Exception as e:
            result = explain(e, stream=stream, use_color=False)
        
        assert isinstance(result, Explanation)
    
    def test_explain_with_traceback(self):
        """Test explain with traceback information shown."""
        stream = io.StringIO()
        
        try:
            x = 1 / 0
        except Exception as e:
            explain(e, stream=stream, use_color=False, show_traceback=True)
        
        output = stream.getvalue()
        assert "ZeroDivisionError" in output
    
    def test_explain_without_color(self):
        """Test explain without ANSI colors."""
        stream = io.StringIO()
        
        try:
            x = 1 / 0
        except Exception as e:
            explain(e, stream=stream, use_color=False)
        
        output = stream.getvalue()
        # Should not contain ANSI escape codes
        assert "\033[" not in output


class TestSupportedErrors:
    """Tests for supported_errors function."""
    
    def test_returns_list(self):
        """Test that supported_errors returns a list."""
        errors = supported_errors()
        assert isinstance(errors, list)
    
    def test_contains_common_errors(self):
        """Test that common errors are supported."""
        errors = supported_errors()
        assert "ZeroDivisionError" in errors
        assert "TypeError" in errors
        assert "NameError" in errors
        assert "KeyError" in errors
