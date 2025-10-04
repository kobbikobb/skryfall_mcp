from service.scryfall import find_card


def find_card_wants(wants):
    """
    Finds all cards from wants.
    Returns a list of dictionaries with:
        - 'want': the Want object
        - 'card': the Card object if found, else None
    """
    results = []

    for want in wants:
        card = find_card(want.name)
        results.append({"want": want, "card": card})

    return results
