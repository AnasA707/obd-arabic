"""Arabic OBD-II fault-code lookup for automotive students and technicians."""

from .core import filter_by_system, load_codes, lookup_code, make_quiz, related_codes, search_codes

__all__ = ["filter_by_system", "load_codes", "lookup_code", "make_quiz", "related_codes", "search_codes"]
__version__ = "0.5.0"
