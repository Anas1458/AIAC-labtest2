import csv

def load_csv(filename, key_col):
    """Load CSV into an ordered list and dict for joins."""
    rows = []
    lookup = {}
    with open(filename, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            k = row[key_col]
            rows.append(row)
            lookup[k] = row
    return rows, lookup

def inner_join(A_rows, B_lookup, key="id"):
    """Return list of tuples (id, price, qty) where id exists in both A and B."""
    result = []
    for row in A_rows:
        k = row[key]
        if k in B_lookup:
            result.append((k, int(row['price']), int(B_lookup[k]['qty'])))
    return result

def left_join(A_rows, B_lookup, key="id"):
    """Return list of tuples (id, price, qty_or_None) for all A rows."""
    result = []
    for row in A_rows:
        k = row[key]
        if k in B_lookup:
            result.append((k, int(row['price']), int(B_lookup[k]['qty'])))
        else:
            result.append((k, int(row['price']), None))
    return result

# --------------------------
# Example usage & tests
# --------------------------
if __name__ == "__main__":
    # Prepare test data (simulate CSVs in memory as if read from files)
    A_rows = [{'id':'A','price':'10'}, {'id':'B','price':'20'}]
    B_rows = [{'id':'A','qty':'2'}, {'id':'C','qty':'5'}]
    B_lookup = {row['id']: row for row in B_rows}

    # Test joins
    inner = inner_join(A_rows, B_lookup)
    left = left_join(A_rows, B_lookup)

    print("inner=", inner)
    print("left=", left)
