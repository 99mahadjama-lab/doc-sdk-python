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

    def new_deck(self, deck_count=1):
        return self._get(f"/deck/new/shuffle/?deck_count={deck_count}")

    def draw_card(self, deck_id, count=1):
        return self._get(f"/deck/{deck_id}/draw/?count={count}")

    def add_to_pile(self, deck_id, pile_name, cards):
        return self._get(f"/deck/{deck_id}/pile/{pile_name}/add/?cards={cards}")

    def list_pile(self, deck_id, pile_name):
        return self._get(f"/deck/{deck_id}/pile/{pile_name}/list/")

    def card_back_url(self):
        return "https://deckofcardsapi.com/static/img/back.png"
