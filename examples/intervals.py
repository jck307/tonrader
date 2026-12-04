from tonrader import *
from extras import run_formula, print_row, print_frequencies

row = Row(0, 11, 1, 10, 2, 9, 3, 8, 4, 7, 5, 6)

def formula(row):
    # play around with this!

    row = row.ri()
    row = row.swap(9, 11)
    row = row.ri()
    row = row.rotate(1)

    return row

rows = run_formula(formula, row)

print("intervals:")
intervals_list = [row.intervals() for row in rows]
for intervals in intervals_list:
    print_row(intervals, print_missing=False)
print("interval frequencies:")
print_frequencies(intervals_list)

