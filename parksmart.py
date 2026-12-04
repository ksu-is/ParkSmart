import json
from datetime import datetime
from pathlib import Path


SAVE_FILE = Path(__file__).with_name("parking_spot.json")
PARKING_FIELDS = (
    ("location", "Garage or lot"),
    ("level", "Level"),
    ("section", "Row or section"),
    ("note", "Note"),
)


def load_parking_spot():
    try:
        with SAVE_FILE.open("r", encoding="utf-8") as file:
            spot = json.load(file)
    except FileNotFoundError:
        return None
    except (OSError, ValueError):
        print("Could not load the saved parking spot.")
        return None

    required_fields = ("location", "level", "section", "parked_at")
    if not isinstance(spot, dict) or any(
        not isinstance(spot.get(key), str) for key in required_fields
    ):
        print("The saved parking spot is missing required details.")
        return None

    if not isinstance(spot.get("note"), str):
        spot["note"] = ""

    return spot


def save_parking_spot(spot):
    temporary_file = SAVE_FILE.with_suffix(".tmp")

    try:
        with temporary_file.open("w", encoding="utf-8") as file:
            json.dump(spot, file, indent=4)
        temporary_file.replace(SAVE_FILE)
    except OSError:
        print("Could not save the parking spot.")
        return False

    return True


def main():
    print("Welcome to ParkSmart!")
    parking_spot = load_parking_spot()

    while True:
        print("\n1. Save parking spot")
        print("2. View parking spot")
        print("3. Update parking spot")
        print("4. Clear parking spot")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            new_spot = {
                "location": input("Garage or lot: ").strip(),
                "level": input("Level: ").strip(),
                "section": input("Row or section: ").strip(),
                "note": input("Optional note: ").strip(),
                "parked_at": datetime.now().isoformat(timespec="minutes"),
            }

            if save_parking_spot(new_spot):
                parking_spot = new_spot
                print(f"Parking spot saved at {parking_spot['location']}.")

        elif choice == "2":
            if parking_spot is None:
                print("No parking spot saved yet.")
                continue

            print(f"Garage or lot: {parking_spot['location']}")
            print(f"Level: {parking_spot['level']}")
            print(f"Row or section: {parking_spot['section']}")
            if parking_spot["note"]:
                print(f"Note: {parking_spot['note']}")
            print(f"Parked at: {parking_spot['parked_at'].replace('T', ' ')}")
            try:
                parked_at = datetime.fromisoformat(parking_spot["parked_at"])
                elapsed = datetime.now() - parked_at
                total_minutes = max(0, int(elapsed.total_seconds() // 60))
                hours, minutes = divmod(total_minutes, 60)
                print(f"Parked for: {hours} hr {minutes} min")
            except ValueError:
                print("Parking duration is unavailable.")
                
        elif choice == "3":
            if parking_spot is None:
                print("Save a parking spot before updating it.")
                continue

            updated_spot = parking_spot.copy()
            print("Press Enter to keep the current value.")

            for key, label in PARKING_FIELDS:
                value = input(f"{label} [{parking_spot[key]}]: ").strip()
                if value:
                    updated_spot[key] = value

            if save_parking_spot(updated_spot):
                parking_spot = updated_spot
                print("Parking spot updated.")

        elif choice == "4":
            try:
                SAVE_FILE.unlink(missing_ok=True)
            except OSError:
                print("Could not clear the parking spot.")
            else:
                parking_spot = None
                print("No parking spot is saved now.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()