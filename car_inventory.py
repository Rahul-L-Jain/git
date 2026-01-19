from datetime import datetime

inventory = {}

try:
    while True:
        try:
            count = int(input("Enter number of cars to add: "))
            if count <= 0:
                raise ValueError("Number must be positive.")
            break
        except ValueError as e:
            print("Error:", e, "- Please re-enter.")

    for _ in range(count):
        print("\n--- Add New Car ---")

        # VIN input
        while True:
            try:
                vin = input("Enter VIN: ").strip()
                if vin in inventory:
                    raise ValueError("VIN already exists.")
                if not vin:
                    raise ValueError("VIN cannot be empty.")
                break
            except ValueError as e:
                print("Error:", e)

        # Company name
        while True:
            try:
                company = input("Enter Company Name: ").strip()
                if not company:
                    raise ValueError("Company name cannot be empty.")
                break
            except ValueError as e:
                print("Error:", e)

        # Model name
        while True:
            try:
                model = input("Enter Model Name: ").strip()
                if not model:
                    raise ValueError("Model name cannot be empty.")
                break
            except ValueError as e:
                print("Error:", e)

        # Status
        while True:
            try:
                status = input(
                    "Enter Status (Available/Sold/In-Transit/Reserved): "
                ).strip()
                if status not in ("Available", "Sold", "In-Transit", "Reserved"):
                    raise ValueError("Invalid status.")
                break
            except ValueError as e:
                print("Error:", e)

        # Date
        while True:
            try:
                inventory_date = input("Enter Inventory Date (YYYY-MM-DD): ").strip()
                datetime.strptime(inventory_date, "%Y-%m-%d")
                break
            except ValueError:
                print("Error: Invalid date format.")

        inventory[vin] = [company, model, status, inventory_date]

        print(f"Car with VIN {vin} added successfully!")

    print("\nCurrent Car Inventory:")
    for vin in inventory:
        print(vin, "->", ", ".join(inventory[vin]))

except KeyboardInterrupt:
    print("\nOperation cancelled by user.")
except Exception as e:
    print("Unexpected error:", e)
