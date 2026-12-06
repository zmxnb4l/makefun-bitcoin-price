import os
SENTENCE = "$44,000\nFlat close: the $40,832 low holds, but no catalyst arrives to lift it past $44,000."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
