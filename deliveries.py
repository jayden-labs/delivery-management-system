from data import deliveries, statuses


def register_delivery():

    print("\n----- Register A Delivery -----")

    name = input("Client name: ").strip().title()
    email = input("Client email: ").strip().lower()
    description = input("Package description: ").strip().title()
    address = input("Address: ").strip().title()

    try:
        delivery_fee = float(input("Delivery fee: $"))
    except ValueError:
        print("Invalid Input!")
        return

    if delivery_fee < 0:
        print("Invalid Fee!")
        return

    status = input("Status: ").strip().title()

    if status not in statuses:
        print("Invalid Status!")
        return

    print(f"Delivery for {name} registered successfully!")

    deliveries.append(
        {
            "Name": name,
            "Email": email,
            "Description": description,
            "Address": address,
            "Delivery Fee": delivery_fee,
            "Status": status,
        }
    )


def display_deliveries():
    print("\n------ All Deliveries ------")

    if not deliveries:
        print("No deliveries found.")
        return

    for delivery in deliveries:
        for key, value in delivery.items():
            print(key, "→", value)


def search_delivery():
    print("\n------ Search for a Delivery ------")

    found = False

    name = input("Client Name: ").strip().title()

    for delivery in deliveries:
        if delivery.get("Name") == name:
            found = True

            for key, value in delivery.items():
                print(key, "→", value)

    if not found:
        print("Delivery not found")


def update_status():
    print("\n------ Update Delivery Status ------")
    found = False

    name = input("Client Name: ").title().strip()
    status = input("Status: ").title().strip()

    if status not in statuses:
        print("Invalid Status!")
        return

    for delivery in deliveries:
        if delivery.get("Name") == name:
            found = True
            delivery["Status"] = status

            print("Delivery status updated successfully!")
            return

    if not found:
        print("Delivery not found!")


def delete_delivery():
    print("\n------ Delete a Delivery ------")
    found = False

    name = input("Client Name: ").title().strip()

    for delivery in deliveries:
        if delivery.get("Name") == name:
            found = True
            deliveries.remove(delivery)

            print("Delivery deleted successfully!")
            return

    if not found:
        print("Delivery not found!")
