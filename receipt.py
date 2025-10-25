import csv
from datetime import datetime, timedelta

# ============================================================
# Program: receipt.py
# Course: CSE 111 - Week 05 Code-Along Activity
# Author: Kazadi Athanase Muamba
# ============================================================
# Description:
# Reads product and request data from CSV files and prints a
# receipt with itemized list, subtotal, sales tax, and total.
# ============================================================
# === ENHANCEMENTS ===
# Added: "Return by" date (30 days in the future at 9:00 PM)
# Added: "Days until New Year Sale" reminder at the bottom
# ============================================================

def read_dictionary(filename, key_column_index):
    """Reads the contents of a CSV file into a compound dictionary.
    Args:
        filename: the name of the CSV file to read
        key_column_index: the index of the column to use as the key
    Returns:
        A dictionary with keys from the key_column_index column.
    """
    dictionary = {}

    try:
        with open(filename, "rt") as csv_file:
            reader = csv.reader(csv_file)
            next(reader)  # Skip the header line
            for row in reader:
                if len(row) != 0:
                    key = row[key_column_index]
                    dictionary[key] = row

    except FileNotFoundError as not_found_err:
        print("Error: missing file")
        print(not_found_err)
        exit()
    except PermissionError as perm_err:
        print("Error: cannot read file")
        print(perm_err)
        exit()

    return dictionary


def main():
    try:
        # 1. Read products into a dictionary
        products_dict = read_dictionary("products.csv", 0)

        # 2. Open and process the request file
        with open("request.csv", "rt") as request_file:
            reader = csv.reader(request_file)
            next(reader)  # Skip header

            print("Inkom Emporium")
            print("-----------------------------")

            total_items = 0
            subtotal = 0

            # 3. Loop through each request
            for row in reader:
                product_number = row[0]
                quantity = int(row[1])

                try:
                    product_info = products_dict[product_number]
                    name = product_info[1]
                    price = float(product_info[2])

                    print(f"{name}: {quantity} @ {price:.2f}")
                    total_items += quantity
                    subtotal += quantity * price

                except KeyError as key_err:
                    print("Error: unknown product ID in request.csv file")
                    print(key_err)

            # 4. Compute totals
            sales_tax = subtotal * 0.06
            total = subtotal + sales_tax

            print("-----------------------------")
            print(f"Number of Items: {total_items}")
            print(f"Subtotal: {subtotal:.2f}")
            print(f"Sales Tax: {sales_tax:.2f}")
            print(f"Total: {total:.2f}")
            print("Thank you for shopping at the Inkom Emporium.")

            # 5. Print current date and time
            current_date_and_time = datetime.now()
            print(current_date_and_time.strftime("%a %b %d %H:%M:%S %Y"))

            # === ENHANCEMENTS ===
            # Return-by date (30 days later at 9:00 PM)
            return_date = current_date_and_time + timedelta(days=30)
            return_date = return_date.replace(hour=21, minute=0)
            print("Return by:", return_date.strftime("%a %b %d %I:%M %p %Y"))

            # Days until New Year
            new_year = datetime(current_date_and_time.year + 1, 1, 1)
            days_until_new_year = (new_year - current_date_and_time).days
            print(f"Only {days_until_new_year} days until our New Year Sale!")

    except FileNotFoundError as not_found_err:
        print("Error: missing file")
        print(not_found_err)
    except PermissionError as perm_err:
        print("Error: cannot read file")
        print(perm_err)
    except KeyError as key_err:
        print("Error: unknown product ID in the request.csv file")
        print(key_err)


# Call main function
if __name__ == "__main__":
    main()