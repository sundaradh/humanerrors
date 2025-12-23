"""
humanerrors - Convert Python exceptions into human-readable explanations.

A beginner-friendly library that provides clear explanations and fix suggestions
for common Python errors. No AI, fully offline, rule-based.
"""

__version__ = "1.0.0"
__author__ = "humanerrors contributors"

from .explain import explain, get_explanation

__all__ = ["explain", "get_explanation", "__version__"]
