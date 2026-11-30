import json
from datetime import datetime
from pathlib import Path


SAVE_FILE = Path(__file__).with_name("parking_spot.json")


def load_parking_spot():
    try:
        with SAVE_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return None
    except (OSError, json.JSONDecodeError):
        print("Could not load the saved parking spot.")
        return None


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

            try:
                with SAVE_FILE.open("w", encoding="utf-8") as file:
                    json.dump(new_spot, file, indent=4)
            except OSError:
                print("Could not save the parking spot.")
            else:
                parking_spot = new_spot
                print(f"Parking spot saved at {parking_spot['location']}.")

        elif choice == "2":
            if parking_spot is None:
                print("No parking spot saved yet.")
            else:
                print(f"Garage or lot: {parking_spot['location']}")
                print(f"Level: {parking_spot['level']}")
                print(f"Row or section: {parking_spot['section']}")
                if parking_spot["note"]:
                    print(f"Note: {parking_spot['note']}")
                print(f"Parked at: {parking_spot['parked_at'].replace('T', ' ')}")

        elif choice in ("3", "4"):
            print("This option is coming soon.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()