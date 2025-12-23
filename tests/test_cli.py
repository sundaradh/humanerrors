"""
Tests for the CLI module.
"""
import sys
import pytest
from unittest.mock import patch
from cli import create_parser, main


class TestCLIParser:
    """Tests for CLI argument parsing."""
    
    def test_parser_creation(self):
        """Test that parser is created successfully."""
        parser = create_parser()
        assert parser is not None
    
    def test_parser_script_argument(self):
        """Test parsing script argument."""
        parser = create_parser()
        args = parser.parse_args(["script.py"])
        assert args.script == "script.py"
    
    def test_parser_script_with_args(self):
        """Test parsing script with arguments."""
        parser = create_parser()
        args = parser.parse_args(["script.py", "arg1", "arg2"])
        assert args.script == "script.py"
        assert args.args == ["arg1", "arg2"]
    
    def test_parser_no_color_flag(self):
        """Test --no-color flag."""
        parser = create_parser()
        args = parser.parse_args(["--no-color", "script.py"])
        assert args.no_color is True
    
    def test_parser_show_traceback_flag(self):
        """Test --show-traceback flag."""
        parser = create_parser()
        args = parser.parse_args(["--show-traceback", "script.py"])
        assert args.show_traceback is True
    
    def test_parser_list_errors_flag(self):
        """Test --list-errors flag."""
        parser = create_parser()
        args = parser.parse_args(["--list-errors"])
        assert args.list_errors is True


class TestCLIMain:
    """Tests for CLI main function."""
    
    def test_main_no_args_shows_help(self):
        """Test that running with no args shows help."""
        with patch.object(sys, "argv", ["humanerrors"]):
            result = main()
            assert result == 0
    
    def test_main_list_errors(self):
        """Test --list-errors option."""
        with patch.object(sys, "argv", ["humanerrors", "--list-errors"]):
            result = main()
            assert result == 0
    
    def test_main_nonexistent_script(self):
        """Test running a nonexistent script."""
        with patch.object(sys, "argv", ["humanerrors", "nonexistent_script_xyz.py"]):
            result = main()
            assert result == 1
