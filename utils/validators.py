"""
validators.py
-------------
Contains reusable data validation functions.
Ensures data integrity before processing or saving user inputs.
"""

import re

def is_valid_email(email: str) -> bool:
    """
    Validates an email address format using Regular Expressions.
    
    Args:
        email (str): The email string to validate.
        
    Returns:
        bool: True if valid format, False otherwise.
    """
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(pattern, email) is not None

def is_valid_text_length(text: str, min_len: int = 3, max_len: int = 500) -> bool:
    """
    Checks if a string falls within acceptable length bounds.
    """
    if not text:
        return False
    return min_len <= len(text.strip()) <= max_len