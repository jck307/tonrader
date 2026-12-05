from mido import Message, MidiFile, MidiTrack
from tonrader import *
from extras import run_formula, print_row, print_frequencies, flatten

# start_row = Row(0, 11, 1, 10, 2, 9, 3, 8, 4, 7, 5, 6)
# start_row = Row(0, 7, 2, 9, 4, 11, 6, 1, 8, 3, 10, 5)
# start_row = Row(*range(12))
start_row = Row(0, 2, 4, 2, 7, 9, 1, 9, 7, 2, 4, 2)

def formula(row):
    # play around with this!

    # row = row.part(2, 0).merge(row.part(2, 1) * 2 + 1, "ab")
    # row += 1

    # row.swap(8, 10)
    # row = row.rotate(2)
    # row *= 5
    # row += 1

    row = row.part(2, 0).merge(row.part(2, 1), "baabba")
    row = row.ri()
    row += 1

    return row

rows = run_formula(formula, Row(*range(12)), max_rows=20)
rows += run_formula(formula, start_row, max_rows=20)
rows *= 2
print("note frequencies:")
print_frequencies(rows)

# print("intervals:")
# intervals_list = [row.intervals() for row in rows]
# for intervals in intervals_list:
#     print_row(intervals, print_missing=False)

midi = MidiFile()
track = MidiTrack()
midi.tracks.append(track)

velocity = 127
root = 69
time_step = 150

notes = flatten(rows)
octaves = list(reversed(notes))

for (i, note) in enumerate(notes):
    oct_mod = octaves[i % len(octaves)] % 4 - 2
    time_mod = 2 ** (octaves[i % len(octaves)] % 4 - 1)
    note = root + note + oct_mod * 12
    time = time_step if i % 2 == 0 else 0
    time = int(time * time_mod)
    options = dict(note=note, velocity=velocity)
    track.append(Message("note_on", time=time, **options))
    track.append(Message("note_off", time=0, **options))

midi.save("tonrader.midi")

