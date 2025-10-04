"""
Fetch card data from Scryfall
"""

import requests

from model.card import Card


def find_card(card_name):
    """Find card and its price, including purchase links"""
    url = "https://api.scryfall.com/cards/named"
    params = {"fuzzy": card_name}

    req = requests.get(url, params=params, timeout=10)
    req.raise_for_status()
    data = req.json()

    name = data.get("name")
    card_set = data.get("set_name")
    price_usd = data.get("prices", {}).get("usd") or data.get("usd")
    purchase_links = data.get("purchase_uris", {})

    if name is None or card_set is None or price_usd is None:
        return None

    return Card(name, card_set, float(price_usd), purchase_links)
