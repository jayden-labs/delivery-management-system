from data import deliveries


def generate_report():
    print("\n------ LATEST REPORT ------")

    if not deliveries:
        print("No deliveries avaliable for reporting.")
        return

    total_deliveries = len(deliveries)
    total_revenue = 0

    for delivery in deliveries:
        total_revenue += delivery["Delivery Fee"]

    pending_deliveries = 0
    transit_deliveries = 0
    delivered_deliveries = 0

    for delivery in deliveries:
        if delivery["Status"] == "Pending":
            pending_deliveries += 1
        elif delivery["Status"] == "In Transit":
            transit_deliveries += 1
        elif delivery["Status"] == "Delivered":
            delivered_deliveries += 1

    unique_addresses = {delivery["Address"] for delivery in deliveries}

    print(f"Total Deliveries: {total_deliveries}")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Pending deliveries: {pending_deliveries}")
    print(f"In-Transit deliveries: {transit_deliveries}")
    print(f"Delivered deliveries: {delivered_deliveries}")
    print(f"Unique Addresses: {unique_addresses}")
