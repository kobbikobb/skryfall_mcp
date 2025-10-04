from colorama import Fore, init
from texttable import Texttable


def print_card_wants(card_wants):
    init(autoreset=True)  # Initialize colorama

    total_value = 0

    table = Texttable()
    table.set_cols_align(["r", "l", "r", "r"])
    table.set_cols_dtype(["i", "t", "f", "f"])
    table.header(["Qty", "Card Name", "Price", "Total"])

    missing_cards = []

    for card_want in card_wants:

        card = card_want.get("card")
        want = card_want.get("want")

        if card is None:
            missing_cards.append(want.name)
            continue

        line_total = want.quantity * card.price_usd
        total_value += line_total

        table.add_row([want.quantity, card.name, card.price_usd, line_total])

    print(table.draw())
    print(Fore.GREEN + f"\nTotal value: ${total_value:.2f}")

    if missing_cards:
        print(Fore.RED + "\nCards not found:")
        for card_name in missing_cards:
            print(f"- {card_name}")
