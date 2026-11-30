def main():
    print("Welcome to ParkSmart!")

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
        elif choice in ("2", "3", "4"):
            print("This option is coming soon.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()