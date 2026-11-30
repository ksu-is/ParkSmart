def main():
    print("Welcome to ParkSmart!")
    parking_spot = None

    while True:
        print("\n1. Save parking spot")
        print("2. View parking spot")
        print("3. Update parking spot")
        print("4. Clear parking spot")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            parking_spot = {
                "location": input("Garage or lot: ").strip(),
                "level": input("Level: ").strip(),
                "section": input("Row or section: ").strip(),
                "note": input("Optional note: ").strip(),
            }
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

        elif choice in ("3", "4"):
            print("This option is coming soon.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()