#!/usr/bin/env python3
"""
Command-line interface for humanerrors.

This script allows users to run Python scripts and get human-readable
explanations for any unhandled exceptions.

Usage:
    humanerrors yourscript.py [args...]
    python -m humanerrors yourscript.py [args...]
"""
import sys
import argparse
import runpy
from pathlib import Path

from humanerrors import explain, __version__
from humanerrors.utils import format_traceback


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        prog="humanerrors",
        description="Run a Python script and get human-readable explanations for errors.",
        epilog="Example: humanerrors script.py arg1 arg2",
    )
    
    parser.add_argument(
        "script",
        nargs="?",
        help="The Python script to run.",
    )
    
    parser.add_argument(
        "args",
        nargs="*",
        help="Arguments to pass to the script.",
    )
    
    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"humanerrors {__version__}",
    )
    
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable colored output.",
    )
    
    parser.add_argument(
        "--show-traceback",
        action="store_true",
        help="Show the full Python traceback before the explanation.",
    )
    
    parser.add_argument(
        "--list-errors",
        action="store_true",
        help="List all supported error types and exit.",
    )
    
    return parser


def list_supported_errors() -> None:
    """Print a list of all supported error types."""
    from humanerrors.rules import list_supported_errors as get_errors
    
    print("Supported error types:")
    print("-" * 40)
    for error_type in sorted(set(get_errors())):
        print(f"  • {error_type}")
    print("-" * 40)
    print(f"Total: {len(set(get_errors()))} error types")


def run_script(script_path: str, script_args: list[str], show_full_traceback: bool, use_color: bool) -> int:
    """
    Run a Python script and handle any exceptions.
    
    Args:
        script_path: Path to the script to run.
        script_args: Arguments to pass to the script.
        show_full_traceback: Whether to show the full Python traceback.
        use_color: Whether to use colored output.
        
    Returns:
        Exit code (0 for success, 1 for error).
    """
    # Resolve the script path
    script_file = Path(script_path).resolve()
    
    if not script_file.exists():
        print(f"Error: Script not found: {script_path}", file=sys.stderr)
        return 1
    
    if not script_file.is_file():
        print(f"Error: Not a file: {script_path}", file=sys.stderr)
        return 1
    
    # Modify sys.argv for the script
    original_argv = sys.argv.copy()
    sys.argv = [str(script_file)] + script_args
    
    # Add script directory to path
    script_dir = str(script_file.parent)
    if script_dir not in sys.path:
        sys.path.insert(0, script_dir)
    
    try:
        # Run the script
        runpy.run_path(str(script_file), run_name="__main__")
        return 0
        
    except SystemExit as e:
        # Script called sys.exit() - propagate the exit code
        if e.code is None:
            return 0
        elif isinstance(e.code, int):
            return e.code
        else:
            print(e.code, file=sys.stderr)
            return 1
            
    except KeyboardInterrupt:
        print("\nInterrupted by user.", file=sys.stderr)
        return 130  # Standard exit code for SIGINT
        
    except Exception as e:
        # Print full traceback if requested
        if show_full_traceback:
            print("\n" + "=" * 60, file=sys.stderr)
            print("PYTHON TRACEBACK:", file=sys.stderr)
            print("=" * 60, file=sys.stderr)
            print(format_traceback(e), file=sys.stderr)
            print("=" * 60, file=sys.stderr)
        
        # Print human-readable explanation
        print("\n" + "=" * 60, file=sys.stderr)
        print("HUMAN-READABLE EXPLANATION:", file=sys.stderr)
        print("=" * 60, file=sys.stderr)
        explain(e, use_color=use_color, show_traceback=True)
        print("=" * 60 + "\n", file=sys.stderr)
        
        return 1
        
    finally:
        # Restore original sys.argv
        sys.argv = original_argv


def main() -> int:
    """Main entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args()
    
    # Handle --list-errors
    if args.list_errors:
        list_supported_errors()
        return 0
    
    # Check if script was provided
    if not args.script:
        parser.print_help()
        return 0
    
    # Determine color setting
    use_color = not args.no_color
    
    # Run the script
    return run_script(
        script_path=args.script,
        script_args=args.args or [],
        show_full_traceback=args.show_traceback,
        use_color=use_color,
    )


if __name__ == "__main__":
    sys.exit(main())
