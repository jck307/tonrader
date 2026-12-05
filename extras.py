from tonrader import *

RESET = '\x1b[0m'
BG_RGB = '\x1b[48;2;{};{};{}m'
FG_BLACK = '\x1b[30m'
BOLD = '\x1b[1m'
TEXT_STYLE = FG_BLACK + BOLD
CONTRAST = 18
MAX_ROWS = 500

flatten = lambda rows: [note for row in rows for note in row]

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

def get_frequencies(rows):
    result = {}
    for i in range(rows[0].modulus):
        occurences = 0
        for row in rows:
            occurences += row.count(i)
        result[i] = occurences
    return result

def print_frequencies(rows):
    frequencies = get_frequencies(rows)
    for i, occurences in frequencies.items():
        perc = occurences / (rows[0].modulus * len(rows)) * 100
        print(f"    {i:>2}: {occurences} ({perc:.0f}%)")

def run_formula(formula, initial_row, format_value=None, max_rows=None):
    row = initial_row
    rows = [row]

    while len(rows) < (MAX_ROWS if max_rows is None else max_rows):
        print_row(row, format_value=format_value)
        row = formula(row)
        if row in rows:
            rows.append(row)
            break
        rows.append(row)

    print_row(row, format_value=format_value)
    print("found", len(rows), "rows.")

    return rows

