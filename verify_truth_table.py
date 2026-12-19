"""Check the comparator Boolean expressions against truth_table.csv."""
import csv

def comparator(a1, a0, b1, b0):
    xnor1 = 1 - (a1 ^ b1)
    xnor0 = 1 - (a0 ^ b0)
    gt = (a1 & (1 - b1)) | (xnor1 & a0 & (1 - b0))
    lt = ((1 - a1) & b1) | (xnor1 & (1 - a0) & b0)
    eq = xnor1 & xnor0
    return gt, lt, eq

errors = 0
with open("truth_table.csv", newline="") as f:
    for row in csv.DictReader(f):
        a1, a0, b1, b0 = (int(row[k]) for k in ("A1", "A0", "B1", "B0"))
        expected = (int(row["A_gt_B"]), int(row["A_lt_B"]), int(row["A_eq_B"]))
        got = comparator(a1, a0, b1, b0)
        if got != expected or sum(got) != 1:
            errors += 1
            print(f"MISMATCH A={a1}{a0} B={b1}{b0}: expected {expected}, got {got}")

print("All 16 combinations match and are one-hot." if errors == 0 else f"{errors} mismatches.")
