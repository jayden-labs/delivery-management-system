from deliveries import (
    delete_delivery,
    display_deliveries,
    register_delivery,
    search_delivery,
    update_status,
)
from reports import generate_report


def main():
    running = True

    while running:
        print("\n----- Delivery Management System-----")
        print("\n1. Register a Delivery")
        print("2. Display Deliveries")
        print("3. Search for a Delivery")
        print("4. Update Delivery Status")
        print("5. Delete a Delivery")
        print("6. Generate a Report")
        print("7. Exit")

        try:
            choice = int(input("Choose an option: "))
        except ValueError:
            print("Invalid Input!")
            continue

        if choice <= 0 or choice > 7:
            print("Invalid Choice!")
            continue

        if choice == 1:
            register_delivery()
        elif choice == 2:
            display_deliveries()
        elif choice == 3:
            search_delivery()
        elif choice == 4:
            update_status()
        elif choice == 5:
            delete_delivery()
        elif choice == 6:
            generate_report()
        elif choice == 7:
            print("Exiting System...")
            break


if __name__ == "__main__":
    main()
