"""
Fetch prices for wants and print them in the terminal.
"""

from service.card_wants import find_card_wants
from service.printer import print_card_wants
from service.wants import read_wants

if __name__ == "__main__":

    wants = read_wants("wants.txt")
    card_wants = find_card_wants(wants)
    print_card_wants(card_wants)
