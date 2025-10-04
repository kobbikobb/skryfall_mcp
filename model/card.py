"""
Card model
"""


class Card:
    def __init__(self, name, card_set, price_usd, purchase_links=None):
        self.name = name
        self.card_set = card_set
        self.price_usd = price_usd
        self.purchase_links = purchase_links or {}
