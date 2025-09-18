import csv

def sum_csv_column(filename):
    total = 0
    with open(filename, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                total += int(row['value'])
            except (ValueError, KeyError, TypeError):
                # skip invalid rows silently
                continue
    print(total)

if __name__ == "__main__":
    sum_csv_column("input.csv")
