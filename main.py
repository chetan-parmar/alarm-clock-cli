"""Main entry point for the Alarm Clock CLI application.

This module provides an interactive menu-driven interface for managing alarms.
"""

from alarm import validate_time_format
from alarm_manager import AlarmManager


def display_menu() -> None:
    """Display the main menu options."""
    print("\n" + "=" * 40)
    print("       ALARM CLOCK")
    print("=" * 40)
    print("1. Add Alarm")
    print("2. List Alarms")
    print("3. Delete Alarm")
    print("4. Exit")
    print("=" * 40)


def get_user_choice() -> str:
    """Get and validate the user's menu choice.
    
    Returns:
        The validated menu choice as a string
    """
    while True:
        choice = input("\nEnter your choice (1-4): ").strip()
        if choice in ["1", "2", "3", "4"]:
            return choice
        print("Invalid choice. Please enter a number between 1 and 4.")


def add_alarm(manager: AlarmManager) -> None:
    """Handle the add alarm workflow.
    
    Args:
        manager: The AlarmManager instance
    """
    print("\n--- Add Alarm ---")
    
    while True:
        time_str = input("Enter alarm time (HH:MM, 24-hour format): ").strip()
        if validate_time_format(time_str):
            break
        print("Invalid time format. Please use HH:MM (e.g., 14:30)")
    
    label = input("Enter alarm label: ").strip()
    if not label:
        label = "Untitled Alarm"
    
    alarm = manager.add_alarm(time_str, label)
    if alarm:
        print(f"\n✓ Alarm added successfully!")
        print(f"  ID: {alarm.id}")
        print(f"  Time: {alarm.time}")
        print(f"  Label: {alarm.label}")
    else:
        print("\n✗ Failed to add alarm.")


def list_alarms(manager: AlarmManager) -> None:
    """Handle the list alarms workflow.
    
    Args:
        manager: The AlarmManager instance
    """
    print("\n--- Your Alarms ---")
    alarms = manager.list_alarms()
    
    if not alarms:
        print("No alarms set.")
    else:
        for alarm in alarms:
            print(f"  {alarm}")


def delete_alarm(manager: AlarmManager) -> None:
    """Handle the delete alarm workflow.
    
    Args:
        manager: The AlarmManager instance
    """
    print("\n--- Delete Alarm ---")
    alarms = manager.list_alarms()
    
    if not alarms:
        print("No alarms to delete.")
        return
    
    print("Current alarms:")
    for alarm in alarms:
        print(f"  {alarm}")
    
    while True:
        alarm_id_str = input("\nEnter alarm ID to delete: ").strip()
        try:
            alarm_id = int(alarm_id_str)
            break
        except ValueError:
            print("Invalid ID. Please enter a number.")
    
    if manager.delete_alarm(alarm_id):
        print(f"\n✓ Alarm {alarm_id} deleted successfully.")
    else:
        print(f"\n✗ Alarm {alarm_id} not found.")


def main() -> None:
    """Main application loop."""
    manager = AlarmManager()
    manager.start_monitoring()
    
    print("Welcome to Alarm Clock!")
    print("Alarms will trigger in this terminal when their time is reached.")
    
    try:
        while True:
            display_menu()
            choice = get_user_choice()
            
            if choice == "1":
                add_alarm(manager)
            elif choice == "2":
                list_alarms(manager)
            elif choice == "3":
                delete_alarm(manager)
            elif choice == "4":
                print("\nGoodbye!")
                break
    except KeyboardInterrupt:
        print("\n\nInterrupted. Shutting down...")
    finally:
        manager.stop_monitoring()


if __name__ == "__main__":
    main()
