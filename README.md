# Alarm Clock CLI Application

A simple, interactive command-line alarm clock built with Python 3.12+ using only the standard library.

## Features

- **Add Alarm**: Create alarms with custom times and labels
- **List Alarms**: View all configured alarms with their status
- **Delete Alarm**: Remove alarms by their ID
- **Multiple Alarms**: Support for concurrent alarms
- **Terminal Notifications**: Visual alerts when alarms trigger
- **Input Validation**: Ensures strict time format (HH:MM with leading zeros, 24-hour)

## Architecture

The application follows a layered architecture with clear separation of concerns:

```
┌─────────────────────────────────────┐
│         CLI Layer (main.py)         │
│  - Interactive menu                  │
│  - User input handling               │
│  - Command routing                  │
└─────────────────┬───────────────────┘
                  │
┌─────────────────▼───────────────────┐
│   Business Logic (alarm_manager.py) │
│  - Alarm CRUD operations            │
│  - Thread-safe storage              │
│  - Background alarm monitoring      │
└─────────────────┬───────────────────┘
                  │
┌─────────────────▼───────────────────┐
│      Data Model (alarm.py)          │
│  - Alarm dataclass                  │
│  - Validation utilities             │
└─────────────────────────────────────┘
```

### File Descriptions

- **alarm.py**: Data model with the `Alarm` dataclass and time validation utilities
- **alarm_manager.py**: Business logic for alarm management and thread-safe monitoring
- **main.py**: Interactive CLI menu and user interaction handling
- **requirements.txt**: Dependencies (standard library only)

## Installation

1. Ensure Python 3.12+ is installed
2. Clone or download the project
3. No external dependencies required

```bash
python --version  # Should be 3.12 or higher
```

## Usage

Run the application:

```bash
python main.py
```

### Menu Options

1. **Add Alarm**: Set a new alarm with time and label
   - Time format: HH:MM with leading zeros (24-hour, e.g., 09:30, 14:45)
   - Label: Optional description for the alarm

2. **List Alarms**: Display all configured alarms
   - Shows ID, time, label, and status (Active/Triggered)

3. **Delete Alarm**: Remove an alarm by its ID
   - Enter the alarm ID from the list

4. **Exit**: Close the application

### Example Session

```
========================================
       ALARM CLOCK
========================================
1. Add Alarm
2. List Alarms
3. Delete Alarm
4. Exit
========================================

Enter your choice (1-4): 1

--- Add Alarm ---
Enter alarm time (HH:MM, 24-hour format): 14:30
Enter alarm label: Meeting with team

✓ Alarm added successfully!
  ID: 1
  Time: 14:30
  Label: Meeting with team

Enter your choice (1-4): 2

--- Your Alarms ---
  [1] 14:30 - Meeting with team (Active)
```

## Design Decisions

### In-Memory Storage
Alarms are stored in memory only and are lost when the application exits. This simplifies the code for a 30-minute assessment while focusing on core functionality.

### Dataclass for Alarm Model
Using Python's `@dataclass(slots=True)` reduces boilerplate code and provides automatic `__init__`, `__repr__`, and `__eq__` methods. The `slots=True` parameter (Python 3.12+) improves memory efficiency by preventing dynamic attribute creation.

### Interactive CLI Menu
An interactive menu was chosen over command-line arguments to provide a more user-friendly experience and simplify input validation.

### Threading for Alarm Monitoring
A background thread monitors alarms every second, allowing the CLI to remain responsive while alarms are active. Thread safety is ensured using `threading.Lock()`.

### 24-Hour Time Format with Strict Validation
The HH:MM 24-hour format eliminates AM/PM ambiguity. Using `datetime.strptime()` ensures strict validation requiring two-digit hours and minutes with leading zeros (e.g., "09:30" not "9:30").

### Integer IDs for Alarms
Simple integer IDs are used instead of UUIDs for easier user input and better CLI experience.

## Technical Requirements

- Python 3.12+
- Standard library only (no external dependencies)
- Type hints throughout
- Thread-safe alarm storage
- Clean code principles

## AI Usage

AI was used to:
- Refine requirements and scope
- Discuss architecture and design tradeoffs
- Accelerate implementation and documentation

All generated output was reviewed, validated, and tested manually before submission. Final engineering decisions were made based on correctness, maintainability, and the assessment constraints.

## Testing

Manual test cases are provided in `TESTING.md` to verify functionality.

## Limitations

- Alarms are not persisted (lost on application exit)
- No snooze functionality
- No recurring alarms
- No timezone support
- Single-session use only

## License

This is a demonstration project for a coding assessment.
