"""Data model for the Alarm Clock application.

This module defines the Alarm dataclass and validation utilities.
"""

import re
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass(slots=True)
class Alarm:
    """Represents a single alarm with an ID, time, and label.
    
    Attributes:
        id: Unique identifier for the alarm (integer for CLI simplicity)
        time: Alarm time in HH:MM 24-hour format
        label: User-provided description for the alarm
        is_active: Whether the alarm is still pending (not yet triggered)
    """
    id: int
    time: str
    label: str
    is_active: bool = True
    
    def __str__(self) -> str:
        """Return a human-readable representation of the alarm."""
        status = "Active" if self.is_active else "Triggered"
        return f"[{self.id}] {self.time} - {self.label} ({status})"


def validate_time_format(time_str: str) -> bool:
    """Validate that a time string is in strict HH:MM 24-hour format.
    
    Uses regex to enforce strict format before datetime.strptime validation:
    - Two-digit hours (00-23)
    - Two-digit minutes (00-59)
    - Leading zeros required (e.g., "09:30" not "9:30")
    
    Args:
        time_str: Time string to validate (e.g., "14:30")
        
    Returns:
        True if valid, False otherwise
    """
    # First check format with regex to enforce leading zeros
    if not re.match(r'^\d{2}:\d{2}$', time_str):
        return False
    
    # Then validate the actual time values
    try:
        datetime.strptime(time_str, "%H:%M")
        return True
    except ValueError:
        return False
