from music21 import stream, note
import random

melody = stream.Stream()

notes_list = [
    "C4", "D4", "E4", "F4",
    "G4", "A4", "B4", "C5"
]

for i in range(30):
    n = note.Note(random.choice(notes_list))
    n.quarterLength = 1
    melody.append(n)

melody.write('midi', fp='generated_music.mid')

print("Music generated successfully!")