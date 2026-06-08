# Manual Test Cases

This document outlines manual test cases for the Alarm Clock CLI application.

## Test Environment
- Python 3.12+
- Terminal/Command Prompt
- Run with: `python main.py`

## Test Cases

### TC1: Add Valid Alarm
**Steps:**
1. Run the application
2. Select option 1 (Add Alarm)
3. Enter valid time: `14:30`
4. Enter label: `Test Alarm`

**Expected Result:**
- Alarm is added successfully
- Confirmation message shows ID, time, and label
- Alarm appears in list when viewed

### TC2: Add Alarm with Invalid Time Format
**Steps:**
1. Run the application
2. Select option 1 (Add Alarm)
3. Enter invalid time: `25:00` (invalid hour)
4. Or enter: `14:60` (invalid minute)
5. Or enter: `2:30` (missing leading zero - rejected by strict validation)
6. Or enter: `9:05` (missing leading zero - rejected by strict validation)
7. Or enter: `abc` (non-numeric)
8. Or enter: `123:45` (too many digits)

**Expected Result:**
- Error message: "Invalid time format. Please use HH:MM (e.g., 14:30)"
- Prompt repeats until valid time is entered
- No alarm is created
- Note: Strict validation requires exactly two-digit hours and minutes (e.g., "09:30" not "9:30")

### TC3: Add Alarm with Empty Label
**Steps:**
1. Run the application
2. Select option 1 (Add Alarm)
3. Enter valid time: `14:30`
4. Press Enter without entering a label

**Expected Result:**
- Alarm is created with default label "Untitled Alarm"
- Confirmation message is displayed

### TC4: List Alarms - Empty List
**Steps:**
1. Run the application
2. Select option 2 (List Alarms) without adding any alarms

**Expected Result:**
- Message: "No alarms set."

### TC5: List Alarms - With Data
**Steps:**
1. Run the application
2. Add 2-3 alarms with different times and labels
3. Select option 2 (List Alarms)

**Expected Result:**
- All alarms are displayed
- Each alarm shows ID, time, label, and status
- Format: `[ID] HH:MM - Label (Status)`

### TC6: Delete Existing Alarm
**Steps:**
1. Run the application
2. Add an alarm (note the ID)
3. Select option 3 (Delete Alarm)
4. Enter the alarm ID

**Expected Result:**
- Message: "Alarm [ID] deleted successfully."
- Alarm no longer appears in list

### TC7: Delete Non-Existent Alarm
**Steps:**
1. Run the application
2. Select option 3 (Delete Alarm)
3. Enter an ID that doesn't exist (e.g., 999)

**Expected Result:**
- Message: "Alarm 999 not found."
- No alarms are deleted

### TC8: Delete Alarm with Invalid ID
**Steps:**
1. Run the application
2. Select option 3 (Delete Alarm)
3. Enter non-numeric input (e.g., "abc")

**Expected Result:**
- Error message: "Invalid ID. Please enter a number."
- Prompt repeats until valid ID is entered

### TC9: Alarm Triggering
**Steps:**
1. Check current time
2. Run the application
3. Add an alarm for 1 minute in the future
4. Wait for the alarm to trigger
5. Keep the application running

**Expected Result:**
- When alarm time is reached, notification appears:
  ```
  ==================================================
  🔔 ALARM TRIGGERED: [label]
  Time: [HH:MM]
  ==================================================
  ```
- Alarm status changes to "Triggered" in list

### TC10: Multiple Concurrent Alarms
**Steps:**
1. Run the application
2. Add 3 alarms for times 1, 2, and 3 minutes in the future
3. List alarms to verify all are present
4. Wait for all to trigger

**Expected Result:**
- All alarms trigger at their respective times
- Each alarm displays its own notification
- All alarms show "Triggered" status in list

### TC11: Invalid Menu Choice
**Steps:**
1. Run the application
2. Enter a number outside 1-4 (e.g., 5, 0, 9)
3. Or enter non-numeric input (e.g., "abc")

**Expected Result:**
- Error message: "Invalid choice. Please enter a number between 1 and 4."
- Menu redisplays
- Prompt repeats until valid choice is entered

### TC12: Graceful Exit
**Steps:**
1. Run the application
2. Select option 4 (Exit)

**Expected Result:**
- Message: "Goodbye!"
- Application terminates cleanly
- No error messages

### TC13: Keyboard Interrupt
**Steps:**
1. Run the application
2. Press Ctrl+C during operation

**Expected Result:**
- Message: "Interrupted. Shutting down..."
- Application terminates cleanly
- Monitoring thread stops properly

### TC14: Add Alarm After Triggering
**Steps:**
1. Run the application
2. Add an alarm for 1 minute in the future
3. Wait for it to trigger
4. Add another alarm

**Expected Result:**
- New alarm is added successfully
- New alarm gets a new ID (incremented)
- Both alarms appear in list (one triggered, one active)

### TC15: Delete Triggered Alarm
**Steps:**
1. Run the application
2. Add an alarm and wait for it to trigger
3. Select option 3 (Delete Alarm)
4. Enter the triggered alarm's ID

**Expected Result:**
- Alarm is deleted successfully
- It no longer appears in list

## Edge Cases Covered

- Invalid time formats (hours > 23, minutes > 59, missing leading zeros)
- Empty labels
- Non-existent alarm IDs
- Invalid menu choices
- Keyboard interrupts
- Multiple concurrent alarms
- Adding alarms after others have triggered
- Deleting triggered alarms

## Success Criteria

All test cases should pass without errors. The application should:
- Validate all user inputs
- Handle edge cases gracefully
- Trigger alarms at the correct time
- Maintain thread safety
- Clean up resources on exit
