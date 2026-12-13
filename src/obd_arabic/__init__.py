"""Arabic OBD-II fault-code lookup for automotive students and technicians."""

from .core import filter_by_system, load_codes, lookup_code, search_codes

__all__ = ["filter_by_system", "load_codes", "lookup_code", "search_codes"]
__version__ = "0.2.0"
