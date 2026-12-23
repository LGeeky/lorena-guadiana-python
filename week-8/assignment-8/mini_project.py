import csv

FILE_PATH = "../data/messy_data.csv"


def main():
    rows_attempted = 0
    clean_rows = []
    skipped = []

    try:
        with open(FILE_PATH, newline="") as file:
            reader = csv.DictReader(file)

            for row_num, row in enumerate(reader, start=1):
                rows_attempted += 1

                # DictReader stores extra fields under a None key
                if None in row:
                    skipped.append(f"Row {row_num}: extra column detected - skipped")
                    continue

                try:
                    amount = float(row["amount"])
                    clean_rows.append(
                        {
                            "name": row["name"],
                            "category": row["category"],
                            "amount": amount,
                        }
                    )
                except KeyError as error:
                    skipped.append(f"Row {row_num}: KeyError - missing column {error}")
                except (ValueError, TypeError):
                    skipped.append(
                        f"Row {row_num}: ValueError - could not convert "
                        f"{row['amount']!r} to float"
                    )

    except FileNotFoundError:
        print(f"Error: {FILE_PATH} was not found. Please check the file path and try again.")
        return

    print("=== CSV Report ===")
    print(f"{'Rows attempted:':<16}{rows_attempted:>3}")
    print(f"{'Rows parsed:':<16}{len(clean_rows):>3}")
    print(f"{'Rows skipped:':<16}{len(skipped):>3}")

    print("\nSkipped rows:")
    for message in skipped:
        print(f"  {message}")

    print("\nClean data:")
    for row in clean_rows:
        print(f"  {row['name']} | {row['category']} | ${row['amount']:.2f}")


if __name__ == "__main__":
    main()