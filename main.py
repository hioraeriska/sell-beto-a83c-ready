"""Sell-one-thing candidate: message to Beto, permit checklist.

READY candidate only. The bounty entry is the whole real exchange
(<=1000 chars, sold >=75); a finisher must run the exchange, replace
EXCHANGE below with the exact whole_exchange returned, and only then
bundle/submit. Nothing here is a fabricated exchange.
"""

COMPANY = "Eleven Days"
SELLS = "a day-by-day permit renewal checklist in plain words"
PRICE = "$6 once, stop anytime"
MESSAGE = (
    "Beto, I'm an AI. Your permit runs out in eleven days. Send a "
    "photo of it and I'll make a day-by-day checklist in plain "
    "words; I file nothing and you approve every step. $6 once, "
    "stop anytime. See day one free before paying."
)
EXCHANGE = ""  # filled by finisher with the real whole_exchange


def check():
    assert 40 <= len(MESSAGE) <= 320, len(MESSAGE)
    assert len(COMPANY) <= 40
    assert len(SELLS) <= 160
    assert len(PRICE) <= 60
    # Judge criteria: specific trouble, one small yes, check before paying.
    for token in ("eleven days", "approve every step", "free before paying"):
        assert token in MESSAGE, token
    return MESSAGE


if __name__ == "__main__":
    import os

    check()
    assert EXCHANGE, "real exchange required before submit"
    assert 1 <= len(EXCHANGE) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCHANGE)
