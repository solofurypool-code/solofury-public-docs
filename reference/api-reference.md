# SoloFury API

*Updated 25 December 2026.* Live data for 8 coins. Read-only, free, no key. The full and current reference is at [solofury.com/api-docs](https://solofury.com/api-docs/).

## Base path per coin

| Coin | Base path |
|---|---|
| BTC | `/api-btc` |
| BCH | `/api` |
| BC2 | `/api-bc2` |
| BCH2 | `/api-bch2` |
| XEC | `/api-xec` |
| DGB | `/api-dgb` |
| LTC | `/api-ltc` |
| DOGE | `/api-doge` |

```bash
curl -s "https://solofury.com/api-btc/pool?blocchi=50"
```

## Main endpoints

| Endpoint | What it gives |
|---|---|
| `GET {base}/pool?blocchi=50` | Hashrate, miners, round, network and the last 50 blocks. Without `blocchi=50` you get every block ever found: much heavier |
| `GET {base}/client/ADDRESS` | One address: hashrate, best share, each machine |
| `GET {base}/client/ADDRESS/chart?hours=24` | Hashrate over time, 1 to 720 hours |
| `GET {base}/network` | Height, difficulty and network hashrate |
| `GET {base}/network/history?hours=168` | Difficulty and network hashrate over time |
| `GET {base}/info/chart?hours=24` | Pool hashrate over time |
| `GET /api/solo-odds?coin=dgb&hr=1.2&unit=th` | Odds and average time for a hashrate |
| `GET /blocks-data/recent.json` | Latest blocks of all coins, very light |

## Reading the numbers

- Hashrate is in H/s: divide by 10^12 for TH/s.
- `timestamp` is in Unix seconds; `lastSeen`, `startTime` and `label` are ISO 8601, UTC.
- `accepted` and `rejected` are work (sum of share difficulties), not a number of shares.
- `null` means unknown, `0` is a measured zero.
- Litecoin and Dogecoin show the same hashrate because they are the same machines: never add them up.
- On DigiByte, difficulty and hashrate refer to the SHA-256 algorithm only.
- Luck above 100% is normal. Every share has the same chance: a long round does not bring the block closer.
- Average time to a block, in seconds: `networkDifficulty` × 2^32 ÷ hashrate.

Please keep requests to about one per second.

---

[← Back to README](../README.md)
