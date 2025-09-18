import csv

def sum_csv_column(filename):
    total = 0
    skipped = 0
    with open(filename, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                total += int(row['value'])
            except (ValueError, TypeError, KeyError):
                skipped += 1
    print(total)
    print(f"Skipped rows: {skipped}")  # optional transparency
    return total, skipped

# -----------------------
# Unit test / demo
# -----------------------
if __name__ == "__main__":
    # Simulated test data (write sample file)
    sample = """id,value
1,10
2,NA
3,7
"""
    with open("input.csv", "w") as f:
        f.write(sample)

    total, skipped = sum_csv_column("input.csv")
    assert total == 17, "Total should be 17"
    assert skipped == 1, "One row should be skipped"
