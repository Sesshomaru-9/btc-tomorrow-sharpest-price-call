# BTC Tomorrow: Sharpest Price Call Wins

A make.fun entry program. `main.py` (Python 3.13, standard library only)
writes a one-sentence BTC call for tomorrow to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

## The call

> Tomorrow BTC fades from $46,850 toward $44,000 as the rebound from the
> $40,844 low stalls under $48,750 and traders de-risk ahead of the FOMC
> decision; the call is dead if BTC trades above $48,750.

- Direction: bearish fade toward $44,000 from ~$46,850.
- Catalyst: the FOMC decision due tomorrow (9 Dec 2026); the meeting
  opens today (8 Dec).
- Invalidation: BTC trading above $48,750 (just above the 24h high of
  $48,736.60).

## Basis (live prices, 8 Dec 2026 ~08:05 WIB)

- Coinbase spot $46,848.91; Kraken $46,840; Binance.US $46,904.07;
  CoinGecko $46,960 (+1.79% 24h).
- 24h range $45,846.10–$48,736.60; rebound low $40,844 on 5 Dec.
- Binance.com API was geo-blocked from the build machine, so the price
  was cross-checked across Coinbase, Kraken, Binance.US and CoinGecko.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Bounty

- Competition: `u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94`
- Deadline: 9 Dec 2026 07:00 WIB (2026-12-09T00:00:00Z)
- Gate: `/output/entry.txt`, UTF-8, 1–400 characters, 1–2 sentences.
