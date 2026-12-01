from tonrader import *

RESET = '\x1b[0m'
BG_RGB = '\x1b[48;2;{};{};{}m'
FG_BLACK = '\x1b[30m'
BOLD = '\x1b[1m'
TEXT_STYLE = FG_BLACK + BOLD
CONTRAST = 18
MAX_ROWS = 500

def print_row(row, format_value=None, print_missing=True):
    format_value = str if format_value is None else format_value
    missing = set(range(row.modulus)) ^ set(row)
    if print_missing and len(missing) != 0:
        missing = f"(missing {len(missing)}: " + ", ".join(str(i) for i in missing) + ")"
    else:
        missing = ""
    print("".join([
        f"{BG_RGB}{TEXT_STYLE} {format_value(i):>3} ".format(
            255-CONTRAST*i*(12//row.modulus),
            255-CONTRAST*i*(12//row.modulus),
            255
        ) for i in row
    ]) + RESET, missing)

def print_frequencies(rows):
    print("frequencies:")
    for i in range(rows[0].modulus):
        occurences = 0
        for row in rows:
            occurences += row.count(i)
        perc = occurences / (row.modulus * len(rows)) * 100
        print(f"    {i:>2}: {occurences} ({perc:.0f}%)")

def run_formula(formula, initial_row, format_value=None):
    row = initial_row
    rows = [row]

    while len(rows) < MAX_ROWS:
        print_row(row, format_value=format_value)
        row = formula(row)
        if row in rows:
            rows.append(row)
            break
        rows.append(row)

    print_row(row, format_value=format_value)
    print("found", len(rows), "rows.")

    return rows

