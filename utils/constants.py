"""
constants.py
------------
Stores immutable application constants, static lists, and enum-like structures.
Separating constants improves readability and prevents "magic strings".
"""

# Navigation definitions
MAIN_MENU = ["Home", "Dashboard", "Features", "Reports"]
USER_MENU = ["Profile", "History", "Contact", "About"]

# Status definitions
STATUS_OK = "OK"
STATUS_WARNING = "WARNING"
STATUS_ERROR = "ERROR"
STATUS_UNKNOWN = "UNKNOWN"

# Placeholder Messages
MSG_UNDER_CONSTRUCTION = "This module is scheduled for Phase 2 implementation."
MSG_SAVE_SUCCESS = "Data successfully saved to system."