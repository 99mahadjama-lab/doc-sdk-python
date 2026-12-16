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
| `new_deck(deck_count=1, shuffle=True, jokers=False, cards=None)` | Creates a new deck and returns the response, including `deck_id`. `deck_count` combines several decks, `shuffle=False` gives the cards in order, `jokers=True` adds two jokers, and `cards` builds a partial deck from card codes, e.g. `"AS,KH,0D"`. Options can be combined. |
| `draw_card(deck_id, count=1)` | Draws cards from the top of the deck. Pass `deck_id="new"` to shuffle a new deck and draw in one call. |
| `reshuffle(deck_id, remaining=False)` | Gathers every card back (piles included) and shuffles the deck. `remaining=True` shuffles only the cards left in the main deck, leaving piles and drawn cards where they are. |
| `add_to_pile(deck_id, pile_name, cards)` | Adds drawn cards to a named pile. The pile is created if it doesn't exist. `cards` is a comma-separated string of card codes, e.g. `"JH"` or `"JH,AS"`. |
| `list_pile(deck_id, pile_name)` | Lists the cards in a pile, plus the card count for every pile. The last card in the list is the top of the pile. |
| `shuffle_pile(deck_id, pile_name)` | Shuffles the cards in a pile. |
| `draw_from_pile(deck_id, pile_name, count=1, position="top", cards=None)` | Draws from a pile. `position` is `"top"`, `"bottom"` or `"random"`. `cards` draws specific card codes instead (then `count` and `position` are ignored), and raises `RuntimeError` naming any that aren't in the pile. |
| `return_cards(deck_id, pile_name=None, cards=None)` | Returns cards to the main deck. Leave out `pile_name` to return loose drawn cards, or pass it to return a pile. `cards` returns only those card codes. |
| `card_back_url()` | Returns the URL of the card-back image. Makes no API call. |

All API methods return the JSON response as a Python dictionary.

### Card codes

A code is the value followed by the suit: `A`, `2`-`9`, `0` (ten), `J`, `Q`, `K`, then `S`, `D`, `C` or `H`. So the ten of hearts is `0H`. Codes are not case-sensitive.

### Moving a card between piles

Draw it from the first pile, then add it to the second:

```python
client.draw_from_pile(deck_id, "pile1", cards="AS")
client.add_to_pile(deck_id, "pile2", "AS")
```

## Errors

- **HTTP errors** (4xx or 5xx) raise `requests.HTTPError`.
- **Network problems** (no connection, DNS failure) raise `requests.ConnectionError`.
- **API errors**, where the call succeeds but the API returns `"success": false` (for example, drawing more cards than remain), raise `RuntimeError` with the API's error message.

## Known API quirks

These come from the Deck of Cards API itself. The API reports success, so the SDK can't catch them; check for them in your app.

- **Joker codes in `cards` are ignored.** `new_deck(cards="AS,X1,X2")` gives a 1-card deck. Use `jokers=True` instead.
- **Adding a card that hasn't been drawn does nothing.** `add_to_pile` returns `success: true`, but the pile stays the same. Draw the card first, or compare the pile's `remaining` count before and after.
- **Piles don't work on multi-deck shoes.** On a deck made with `deck_count` greater than 1, `add_to_pile` returns `success: true` but the pile stays empty.

## Requirements

- Python 3.8+
- `requests` (installed automatically)