"""
Handle card wants.
"""

from model.want import Want


def read_wants(file_path):

    wants = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            parts = line.split(" ", 1)
            if len(parts) != 2:
                print(f"Skipping invalid line: {line}")
                continue

            quantity_str, card_name = parts

            try:
                quantity = int(quantity_str)
            except ValueError:
                print(f"Skipping invalid quantity for card: {card_name}")
                continue

            wants.append(Want(card_name, quantity))

    return wants
