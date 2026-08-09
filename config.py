"""
config.py
---------
Centralized configuration file for the Streamlit application.
Storing settings here ensures consistency and makes it easy to update
the application's theme, metadata, and constants from a single location.
"""

# Application Metadata
APP_NAME = "Data Analytics Platform"
APP_VERSION = "1.0.0-alpha"
DEVELOPER_NAME = "AI Engineering Team"
APP_DESCRIPTION = "A professional Python-based Data Analytics and ML platform."

# Page Configuration Settings
PAGE_TITLE_PREFIX = "DAP | "
PAGE_ICON = "📊"
LAYOUT_STYLE = "wide"
SIDEBAR_STATE = "expanded"

# Theme Settings (Placeholder for future custom styling parameters)
THEME_COLOR_PRIMARY = "#4F8BF9"
THEME_COLOR_SECONDARY = "#1E1E1E"

# Application Constants
MAX_UPLOAD_SIZE_MB = 200
SUPPORTED_FILE_TYPES = ["csv", "xlsx", "json"]

# Future Module Toggles
ENABLE_DEEP_LEARNING = False  # Set to True when Phase 2 starts