"""Business logic for the Alarm Clock application.

This module manages alarm CRUD operations and monitoring.
"""

import threading
import time
from datetime import datetime
from typing import List, Optional

from alarm import Alarm, validate_time_format


class AlarmManager:
    """Manages alarm storage, operations, and monitoring.
    
    This class provides thread-safe alarm management with background
    monitoring to trigger alarms when their time is reached.
    """
    
    def __init__(self) -> None:
        """Initialize the alarm manager with empty storage and monitoring."""
        self._alarms: List[Alarm] = []
        self._next_id: int = 1
        self._lock: threading.Lock = threading.Lock()
        self._monitoring_thread: Optional[threading.Thread] = None
        self._stop_monitoring: bool = False
        self._triggered_alarms: set[int] = set()
    
    def add_alarm(self, time_str: str, label: str) -> Optional[Alarm]:
        """Add a new alarm with the specified time and label.
        
        Args:
            time_str: Time in HH:MM 24-hour format
            label: User-provided description for the alarm
            
        Returns:
            The created Alarm object, or None if validation fails
        """
        if not validate_time_format(time_str):
            return None
        
        with self._lock:
            alarm = Alarm(id=self._next_id, time=time_str, label=label)
            self._alarms.append(alarm)
            self._next_id += 1
            return alarm
    
    def list_alarms(self) -> List[Alarm]:
        """Return a list of all alarms.
        
        Returns:
            List of all Alarm objects
        """
        with self._lock:
            return self._alarms.copy()
    
    def delete_alarm(self, alarm_id: int) -> bool:
        """Delete an alarm by its ID.
        
        Args:
            alarm_id: The ID of the alarm to delete
            
        Returns:
            True if deleted, False if alarm not found
        """
        with self._lock:
            for i, alarm in enumerate(self._alarms):
                if alarm.id == alarm_id:
                    self._alarms.pop(i)
                    self._triggered_alarms.discard(alarm_id)
                    return True
            return False
    
    def start_monitoring(self) -> None:
        """Start the background thread to monitor and trigger alarms."""
        if self._monitoring_thread is None or not self._monitoring_thread.is_alive():
            self._stop_monitoring = False
            self._monitoring_thread = threading.Thread(
                target=self._monitor_alarms,
                daemon=True
            )
            self._monitoring_thread.start()
    
    def stop_monitoring(self) -> None:
        """Stop the background monitoring thread."""
        self._stop_monitoring = True
        if self._monitoring_thread and self._monitoring_thread.is_alive():
            self._monitoring_thread.join(timeout=2)
    
    def _monitor_alarms(self) -> None:
        """Background thread that checks alarms every second.
        
        This method runs in a separate thread and checks if any alarm's
        time matches the current time. When a match is found, it triggers
        a notification and marks the alarm as triggered.
        """
        while not self._stop_monitoring:
            current_time = datetime.now().strftime("%H:%M")
            
            with self._lock:
                for alarm in self._alarms:
                    if (alarm.is_active and 
                        alarm.time == current_time and 
                        alarm.id not in self._triggered_alarms):
                        self._trigger_alarm(alarm)
                        self._triggered_alarms.add(alarm.id)
            
            time.sleep(1)
    
    def _trigger_alarm(self, alarm: Alarm) -> None:
        """Display a notification when an alarm is triggered.
        
        Args:
            alarm: The alarm that was triggered
        """
        print("\n" + "=" * 50)
        print(f"🔔 ALARM TRIGGERED: {alarm.label}")
        print(f"Time: {alarm.time}")
        print("=" * 50 + "\n")
        alarm.is_active = False
