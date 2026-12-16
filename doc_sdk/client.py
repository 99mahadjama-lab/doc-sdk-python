import requests


class DeckOfCardsClient:
    def __init__(self, base_url="https://deckofcardsapi.com/api"):
        self.base_url = base_url

    def _get(self, path):
        response = requests.get(f"{self.base_url}{path}")
        response.raise_for_status()
        data = response.json()
        if not data.get("success", True):
            raise RuntimeError(data.get("error", "API call failed"))
        return data

    def new_deck(self, deck_count=1, shuffle=True, jokers=False, cards=None):
        """Create a new deck.

        deck_count: how many decks to combine (default 1)
        shuffle:    True for shuffled, False for in order
        jokers:     True to add two jokers
        cards:      card codes for a partial deck, e.g. "AS,KH,0D"
        """
        path = "/deck/new/shuffle/" if shuffle else "/deck/new/"
        path += f"?deck_count={deck_count}"
        if jokers:
            path += "&jokers_enabled=true"
        if cards:
            path += f"&cards={cards}"
        return self._get(path)

    def draw_card(self, deck_id, count=1):
        """Draw cards from the top of the deck.

        Pass deck_id="new" to shuffle a new deck and draw in one call.
        """
        return self._get(f"/deck/{deck_id}/draw/?count={count}")

    def reshuffle(self, deck_id, remaining=False):
        """Reshuffle an existing deck.

        remaining: True to shuffle only the cards left in the main deck,
                   leaving piles and drawn cards where they are
        """
        path = f"/deck/{deck_id}/shuffle/"
        if remaining:
            path += "?remaining=true"
        return self._get(path)

    def add_to_pile(self, deck_id, pile_name, cards):
        """Add drawn cards to a pile. The pile is created if it doesn't exist."""
        return self._get(f"/deck/{deck_id}/pile/{pile_name}/add/?cards={cards}")

    def list_pile(self, deck_id, pile_name):
        """List the cards in a pile, plus the card count for every pile."""
        return self._get(f"/deck/{deck_id}/pile/{pile_name}/list/")

    def shuffle_pile(self, deck_id, pile_name):
        """Shuffle the cards in a pile."""
        return self._get(f"/deck/{deck_id}/pile/{pile_name}/shuffle/")

    def draw_from_pile(self, deck_id, pile_name, count=1, position="top", cards=None):
        """Draw cards from a pile.

        count:    how many cards to draw (default 1)
        position: "top", "bottom" or "random"
        cards:    specific card codes to draw, e.g. "AS,KH"
                  (if given, count and position are ignored)
        """
        path = f"/deck/{deck_id}/pile/{pile_name}/draw/"
        if cards:
            data = self._get(f"{path}?cards={cards}")
            got = {card["code"] for card in data["cards"]}
            missing = [code for code in cards.upper().split(",") if code not in got]
            if missing:
                raise RuntimeError(f"Not in pile '{pile_name}': {', '.join(missing)}")
            return data
        if position in ("bottom", "random"):
            path += f"{position}/"
        return self._get(f"{path}?count={count}")

    def return_cards(self, deck_id, pile_name=None, cards=None):
        """Return cards to the main deck.

        pile_name: return from this pile; leave out to return loose drawn cards
        cards:     only return these card codes, e.g. "AS,KH"; leave out for all
        """
        if pile_name:
            path = f"/deck/{deck_id}/pile/{pile_name}/return/"
        else:
            path = f"/deck/{deck_id}/return/"
        if cards:
            path += f"?cards={cards}"
        return self._get(path)

    def card_back_url(self):
        """Return the URL of the card-back image. Makes no API call."""
        return "https://deckofcardsapi.com/static/img/back.png"
