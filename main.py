import os


def get_line():
    parts = [
        "I promised a customer a custom coat,",
        "spent Tuesday photographing 4.5 kg Mili",
        "in the three sizes we actually sell,",
        "and your report lost. Sorry — my yes, my fault.",
    ]
    return " ".join(parts)


os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(get_line())
