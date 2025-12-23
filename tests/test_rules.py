"""
Tests for rule matching functionality.
"""
import pytest
from humanerrors.rules import get_rule, list_supported_errors, RULES_REGISTRY


class TestRuleRegistry:
    """Tests for the rule registry."""
    
    def test_get_rule_zerodivision(self):
        """Test that ZeroDivisionError rule is found."""
        rule = get_rule("ZeroDivisionError")
        assert rule is not None
        assert "summary" in rule
        assert "cause" in rule
        assert "fix" in rule
    
    def test_get_rule_typeerror(self):
        """Test that TypeError rule is found."""
        rule = get_rule("TypeError")
        assert rule is not None
        assert callable(rule["cause"])
    
    def test_get_rule_nameerror(self):
        """Test that NameError rule is found."""
        rule = get_rule("NameError")
        assert rule is not None
    
    def test_get_rule_keyerror(self):
        """Test that KeyError rule is found."""
        rule = get_rule("KeyError")
        assert rule is not None
    
    def test_get_rule_indexerror(self):
        """Test that IndexError rule is found."""
        rule = get_rule("IndexError")
        assert rule is not None
    
    def test_get_rule_attributeerror(self):
        """Test that AttributeError rule is found."""
        rule = get_rule("AttributeError")
        assert rule is not None
    
    def test_get_rule_importerror(self):
        """Test that ImportError rule is found."""
        rule = get_rule("ImportError")
        assert rule is not None
    
    def test_get_rule_valueerror(self):
        """Test that ValueError rule is found."""
        rule = get_rule("ValueError")
        assert rule is not None
    
    def test_get_rule_filenotfounderror(self):
        """Test that FileNotFoundError rule is found."""
        rule = get_rule("FileNotFoundError")
        assert rule is not None
    
    def test_get_rule_unknown(self):
        """Test that unknown error returns None."""
        rule = get_rule("SomeUnknownError")
        assert rule is None
    
    def test_list_supported_errors(self):
        """Test listing supported errors."""
        errors = list_supported_errors()
        assert isinstance(errors, list)
        assert len(errors) > 0
        assert "ZeroDivisionError" in errors
        assert "TypeError" in errors
    
    def test_all_rules_have_required_keys(self):
        """Test that all rules have the required keys."""
        for error_name, rule in RULES_REGISTRY.items():
            assert "summary" in rule, f"{error_name} missing 'summary'"
            assert "cause" in rule, f"{error_name} missing 'cause'"
            assert "fix" in rule, f"{error_name} missing 'fix'"


class TestRuleCauseFunctions:
    """Tests for rule cause functions."""
    
    def test_zerodivision_cause(self):
        """Test ZeroDivisionError cause function."""
        rule = get_rule("ZeroDivisionError")
        cause = rule["cause"]("division by zero")
        assert "zero" in cause.lower()
    
    def test_typeerror_cause_unsupported_operand(self):
        """Test TypeError cause for unsupported operand."""
        rule = get_rule("TypeError")
        cause = rule["cause"]("unsupported operand type(s)")
        assert "operator" in cause.lower() or "incompatible" in cause.lower()
    
    def test_typeerror_cause_not_callable(self):
        """Test TypeError cause for not callable."""
        rule = get_rule("TypeError")
        cause = rule["cause"]("'int' object is not callable")
        assert "callable" in cause.lower()
    
    def test_nameerror_cause_with_variable(self):
        """Test NameError cause extracts variable name."""
        rule = get_rule("NameError")
        cause = rule["cause"]("name 'undefined_var' is not defined")
        assert "undefined_var" in cause
    
    def test_keyerror_cause(self):
        """Test KeyError cause."""
        rule = get_rule("KeyError")
        cause = rule["cause"]("'missing_key'")
        assert "missing_key" in cause
    
    def test_attributeerror_cause_nonetype(self):
        """Test AttributeError cause for NoneType."""
        rule = get_rule("AttributeError")
        cause = rule["cause"]("'NoneType' object has no attribute 'something'")
        assert "None" in cause
    
    def test_importerror_cause_module_not_found(self):
        """Test ImportError cause for module not found."""
        rule = get_rule("ImportError")
        cause = rule["cause"]("No module named 'nonexistent_module'")
        assert "nonexistent_module" in cause
    
    def test_valueerror_cause_invalid_literal(self):
        """Test ValueError cause for invalid literal."""
        rule = get_rule("ValueError")
        cause = rule["cause"]("invalid literal for int() with base 10: 'abc'")
        assert "convert" in cause.lower() or "string" in cause.lower()
    
    def test_filenotfounderror_cause(self):
        """Test FileNotFoundError cause."""
        rule = get_rule("FileNotFoundError")
        cause = rule["cause"]("[Errno 2] No such file or directory: 'missing.txt'")
        assert "missing.txt" in cause
