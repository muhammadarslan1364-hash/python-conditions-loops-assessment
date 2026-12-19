
def get_integer(prompt, minimum=0):
    """Read and validate an integer greater than or equal to minimum."""
    while True:
        try:
            value = int(input(prompt).strip())
            if value >= minimum:
                return value
            print(f"Invalid input: enter an integer of at least {minimum}.")
        except ValueError:
            print("Invalid input: please enter a whole number.")


def get_non_negative_price(prompt):
    """Read and validate a non-negative medicine price."""
    while True:
        try:
            price = float(input(prompt).strip())
            if price >= 0:
                return price
            print("Invalid input: price cannot be negative.")
        except ValueError:
            print("Invalid input: please enter a valid amount.")


def main():
    print("=" * 48)
    print("       SMART PHARMACY INVENTORY AND SALES")
    print("=" * 48)

    medicine_count = get_integer("How many medicines do you want to process? ", 1)

    total_revenue = 0.0       # Accumulator for the day's revenue.
    restock_count = 0         # Counter for medicines with fewer than 10 units.
    processed_count = 0

    # Process each medicine using a for loop.
    for medicine_number in range(1, medicine_count + 1):
        print(f"\n--- Medicine {medicine_number} of {medicine_count} ---")

        while True:
            medicine_name = input("Enter medicine name: ").strip()
            if medicine_name:
                break
            print("Medicine name cannot be empty.")

        stock = get_integer("Enter available stock: ", 0)
        price = get_non_negative_price("Enter price per unit (Rs.): ")
        quantity_sold = get_integer("Enter quantity sold: ", 0)

        # Do not allow a sale that exceeds the available stock.
        while quantity_sold > stock:
            print(f"Insufficient stock. Only {stock} unit(s) available.")
            quantity_sold = get_integer("Enter quantity sold again: ", 0)

        sale_amount = price * quantity_sold
        remaining_stock = stock - quantity_sold
        total_revenue += sale_amount
        processed_count += 1

        print("\nMedicine Sale Details")
        print(f"Medicine Name  : {medicine_name}")
        print(f"Opening Stock  : {stock}")
        print(f"Quantity Sold  : {quantity_sold}")
        print(f"Price Per Unit : Rs. {price:,.2f}")
        print(f"Sale Amount    : Rs. {sale_amount:,.2f}")
        print(f"Remaining Stock: {remaining_stock}")

        if remaining_stock < 10:
            print("LOW-STOCK WARNING: This medicine needs restocking.")
            restock_count += 1
        else:
            print("Stock Status   : Stock level is sufficient.")

    print("\n" + "=" * 48)
    print("             DAILY PHARMACY REPORT")
    print("=" * 48)
    print(f"Medicines Processed       : {processed_count}")
    print(f"Total Daily Revenue       : Rs. {total_revenue:,.2f}")
    print(f"Medicines Needing Restock : {restock_count}")
    print("=" * 48)


if __name__ == "__main__":
    main()
