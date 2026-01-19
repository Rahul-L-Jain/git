d={}
try:
    i=int(input("Enter number of cars to add: "))
    for _ in range(i):
        vin=int(input("Enter VIN: "))
        if vin in d:
            raise ValueError("VIN already exists in the inventory.")
        cmp=input("Enter Company Name: ")
        mdl=input("Enter Model Name: ")
        status=input("Enter Status (Available/Sold/In-Transit/Reserved): ")
        if status not in ["Available", "Sold", "In-Transit", "Reserved"]:
            raise ValueError("Invalid status entered.")
        inventory_date=input("Enter Inventory Date (YYYY-MM-DD): ")
        if not inventory_date.count('-')==2:
            raise ValueError("Invalid date format. Please use YYYY-MM-DD.")
        if vin in d:
            raise ValueError("VIN already exists in the inventory.")
        else:
            d[vin]={cmp,mdl,status,inventory_date}
            print("Car with VIN", vin, "added successfully.")
    print("\nCurrent Car Inventory:")
    for vin, details in d.items():
        print("VIN:", vin, "Details:", details)
except ValueError as ve:
    print("Error:", ve)
except Exception as e:
    print("An unexpected error occurred:", e)
except KeyboardInterrupt:
    print("\nOperation cancelled by user.")
except IOError :
    print("Input/Output error occurred.")


