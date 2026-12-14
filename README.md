# doc-sdk

A lightweight Python SDK for the [Deck of Cards API](https://deckofcardsapi.com). No API key needed.

## Install

```bash
pip install git+https://github.com/99mahadjama-lab/doc-sdk-python.git
```

Or clone the repo and install locally:

```bash
git clone https://github.com/99mahadjama-lab/doc-sdk-python.git
cd doc-sdk-python
pip install .
```

## Development

To work on the SDK itself, install it in editable mode inside a virtual environment, so changes to the code take effect without reinstalling:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Quick start

```python
from doc_sdk import DeckOfCardsClient

client = DeckOfCardsClient()

deck = client.new_deck()
deck_id = deck["deck_id"]

drawn = client.draw_card(deck_id)
card = drawn["cards"][0]
print(card["value"], card["suit"])   # e.g. JACK HEARTS

client.add_to_pile(deck_id, "pile1", card["code"])
print(client.list_pile(deck_id, "pile1"))
```

## Methods

Every method is standalone: it takes everything it needs as arguments and stores nothing between calls. Your app is responsible for keeping hold of the `deck_id` (for example, in a session).

| Method | What it does |
|---|---|
| `new_deck(deck_count=1)` | Creates and shuffles a new deck. Returns the response, including `deck_id`. |
| `draw_card(deck_id, count=1)` | Draws cards from the top of the deck. |
| `add_to_pile(deck_id, pile_name, cards)` | Adds drawn cards to a named pile. The pile is created if it doesn't exist. `cards` is a comma-separated string of card codes, e.g. `"JH"` or `"JH,AS"`. |
| `list_pile(deck_id, pile_name)` | Lists the cards in a pile, plus the card count for every pile. |
| `card_back_url()` | Returns the URL of the card-back image. Makes no API call. |

All API methods return the JSON response as a Python dictionary.

## Errors

- **HTTP errors** (4xx or 5xx) raise `requests.HTTPError`.
- **Network problems** (no connection, DNS failure) raise `requests.ConnectionError`.
- **API errors**, where the call succeeds but the API returns `"success": false` (for example, drawing more cards than remain), raise `RuntimeError` with the API's error message.

## Requirements

- Python 3.8+
- `requests` (installed automatically)