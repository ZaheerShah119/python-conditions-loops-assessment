
# Smart Pharmacy Inventory and Sales System
# Task 2: Loops, Counters and Accumulators

print("=" * 45)
print(" SMART PHARMACY INVENTORY SYSTEM")
print("=" * 45)

# Get number of medicines
try:
    total_medicines = int(input("Enter number of medicines: "))

    if total_medicines < 0:
        print("Error: Number cannot be negative.")

    else:
        # Initialize counter and accumulator
        total_revenue = 0
        restock_count = 0
        medicines_processed = 0

        # Process each medicine
        for medicine_number in range(1, total_medicines + 1):

            print("\nMedicine Number:", medicine_number)

            # Get medicine details
            medicine_name = input("Enter medicine name: ").strip()

            if medicine_name == "":
                print("Error: Medicine name cannot be empty.")
                continue

            try:
                stock = int(input("Enter available stock: "))
                price = float(input("Enter price per unit: "))
                quantity_sold = int(input("Enter quantity sold: "))

                # Validate medicine information
                if stock < 0 or price < 0 or quantity_sold < 0:
                    print("Error: Values cannot be negative.")
                    continue

                elif quantity_sold > stock:
                    print("Error: Quantity sold exceeds available stock.")
                    continue

                else:
                    # Calculate sale and remaining stock
                    sale_amount = price * quantity_sold
                    remaining_stock = stock - quantity_sold

                    # Update total revenue
                    total_revenue += sale_amount

                    # Update processed medicines counter
                    medicines_processed += 1

                    print("\nMedicine:", medicine_name)
                    print("Sale Amount: Rs.", sale_amount)
                    print("Remaining Stock:", remaining_stock)

                    # Check low stock
                    if remaining_stock < 10:
                        print("Warning: Low stock! Restocking required.")
                        restock_count += 1

                    else:
                        print("Stock Status: Sufficient")

            except ValueError:
                print("Error: Please enter valid numeric values.")

        # Final daily report
        print("\n" + "=" * 45)
        print(" DAILY PHARMACY REPORT")
        print("=" * 45)

        print("Medicines Processed:", medicines_processed)
        print("Total Revenue: Rs.", round(total_revenue, 2))
        print("Medicines Needing Restock:", restock_count)

        print("=" * 45)

except ValueError:
    print("Error: Please enter a valid whole number.")
