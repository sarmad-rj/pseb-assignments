"""
Smart Pharmacy Inventory and Sales System
Processes daily medicine sales using loops, validates stock availability,
issues low-stock warnings, accumulates daily revenue, and generates a summary report.
"""

LOW_STOCK_THRESHOLD = 10


def get_non_empty_text(prompt):
    """Prompt until a non-empty text value is provided."""
    while True:
        text = input(prompt).strip()
        if not text:
            print("Invalid input: This field cannot be empty. Please try again.")
        else:
            return text


def get_validated_int(prompt, min_value=0):
    """Prompt until an integer >= min_value is entered."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = int(raw_value)
        except ValueError:
            print("Invalid input: Please enter a whole number.")
            continue

        if value < min_value:
            print(f"Invalid input: Value must be at least {min_value}.")
        else:
            return value


def get_validated_float(prompt, min_value=0.0):
    """Prompt until a floating-point number >= min_value is entered."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
        except ValueError:
            print("Invalid input: Please enter a valid numeric price.")
            continue

        if value < min_value:
            print(f"Invalid input: Value cannot be less than {min_value}.")
        else:
            return value


def get_valid_quantity_sold(medicine_name, available_stock):
    """
    Prompt for quantity sold and ensure it does not exceed available stock.
    """
    while True:
        quantity_sold = get_validated_int(
            f"Enter quantity sold for {medicine_name}: ", min_value=0
        )
        if quantity_sold > available_stock:
            print(
                f"Stock error: Cannot sell {quantity_sold} units of '{medicine_name}'. "
                f"Only {available_stock} unit(s) available in stock."
            )
        else:
            return quantity_sold


def process_medicine_sale(stock, price_per_unit, quantity_sold):
    """
    Compute sale amount, remaining stock, and restock flag for one medicine.

    Returns:
        tuple: (sale_amount: float, remaining_stock: int, needs_restock: bool)
    """
    sale_amount = quantity_sold * price_per_unit
    remaining_stock = stock - quantity_sold
    needs_restock = remaining_stock < LOW_STOCK_THRESHOLD
    return sale_amount, remaining_stock, needs_restock


def main():
    """Run the Smart Pharmacy Inventory and Sales System."""
    print("=== Smart Pharmacy Inventory and Sales System ===\n")

    medicine_count = get_validated_int(
        "How many medicines do you want to process today? ", min_value=1
    )

    # Accumulators and counters
    total_revenue = 0.0
    medicines_processed = 0
    restock_count = 0
    restock_items = []

    # Process each medicine using a for loop and range()
    for item_number in range(1, medicine_count + 1):
        print(f"\n--- Processing Medicine {item_number} of {medicine_count} ---")
        medicine_name = get_non_empty_text("Enter medicine name: ")
        stock = get_validated_int(f"Enter available stock for {medicine_name}: ", min_value=0)
        price_per_unit = get_validated_float(
            f"Enter price per unit for {medicine_name} (Rs.): ", min_value=0.0
        )
        quantity_sold = get_valid_quantity_sold(medicine_name, stock)

        sale_amount, remaining_stock, needs_restock = process_medicine_sale(
            stock, price_per_unit, quantity_sold
        )

        # Update accumulators and counters
        total_revenue += sale_amount
        medicines_processed += 1

        print(f"\nSummary for '{medicine_name}':")
        print(f"  Sale Amount     : Rs. {sale_amount:,.2f}")
        print(f"  Remaining Stock : {remaining_stock} unit(s)")

        # Check low-stock condition inside the loop
        if needs_restock:
            restock_count += 1
            restock_items.append((medicine_name, remaining_stock))
            print(
                f"  WARNING: Low stock! '{medicine_name}' has only {remaining_stock} "
                f"unit(s) left (below {LOW_STOCK_THRESHOLD})."
            )

    # Print final daily inventory and sales report
    print("\n" + "=" * 55)
    print("         DAILY PHARMACY INVENTORY & SALES REPORT")
    print("=" * 55)
    print(f"Total Medicines Processed : {medicines_processed}")
    print(f"Total Daily Revenue       : Rs. {total_revenue:,.2f}")
    print(f"Medicines Needing Restock : {restock_count}")

    if restock_items:
        print("Restock Alert List:")
        for med_name, rem_stock in restock_items:
            print(f"  - {med_name}: {rem_stock} unit(s) remaining")
    else:
        print("All processed medicines have sufficient stock.")

    print("=" * 55)


if __name__ == "__main__":
    main()

