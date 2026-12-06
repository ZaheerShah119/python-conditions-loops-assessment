
# Smart Pharmacy Inventory and Sales System
# Task 2: Loops, Counters and Accumulators

print("=" * 50)
print("       SMART PHARMACY INVENTORY SYSTEM")
print("=" * 50)

try:
    total_medicines = int(input("Enter number of medicines: "))

    if total_medicines <= 0:
        print("Error: Number of medicines must be greater than zero.")

    else:
        # Initialize counters and accumulator
        total_revenue = 0.0
        restock_count = 0
        medicines_processed = 0
        medicines_skipped = 0

        # Process each medicine
        for medicine_number in range(1, total_medicines + 1):

            print("\n" + "-" * 50)
            print("Medicine Number:", medicine_number)
            print("-" * 50)

            medicine_name = input("Enter medicine name: ").strip()

            if medicine_name == "":
                print("Error: Medicine name cannot be empty.")
                medicines_skipped += 1
                continue

            try:
                stock = int(input("Enter available stock: "))
                price = float(input("Enter price per unit: "))
                quantity_sold = int(input("Enter quantity sold: "))

                # Validate input values
                if stock < 0:
                    print("Error: Stock cannot be negative.")
                    medicines_skipped += 1
                    continue

                elif price < 0:
                    print("Error: Price cannot be negative.")
                    medicines_skipped += 1
                    continue

                elif quantity_sold < 0:
                    print("Error: Quantity sold cannot be negative.")
                    medicines_skipped += 1
                    continue

                elif quantity_sold > stock:
                    print("Error: Quantity sold exceeds available stock.")
                    medicines_skipped += 1
                    continue

                else:
                    # Calculate sales and remaining inventory
                    sale_amount = price * quantity_sold
                    remaining_stock = stock - quantity_sold

                    # Update accumulator and counter
                    total_revenue += sale_amount
                    medicines_processed += 1

                    print("\nMedicine Name:", medicine_name)
                    print("Sale Amount: Rs.", round(sale_amount, 2))
                    print("Remaining Stock:", remaining_stock)

                    # Check stock availability
                    if remaining_stock < 10:
                        print("Warning: Low stock! Restocking required.")
                        restock_count += 1
                    else:
                        print("Stock Status: Sufficient")

            except ValueError:
                print("Error: Please enter valid numeric values.")
                medicines_skipped += 1

        # Display final pharmacy report
        print("\n" + "=" * 50)
        print("          DAILY PHARMACY REPORT")
        print("=" * 50)

        print("Total Medicines Requested:", total_medicines)
        print("Medicines Processed:", medicines_processed)
        print("Medicines Skipped:", medicines_skipped)
        print("Total Revenue: Rs.", round(total_revenue, 2))
        print("Medicines Needing Restock:", restock_count)

        print("=" * 50)

except ValueError:
    print("Error: Please enter a valid whole number.")
