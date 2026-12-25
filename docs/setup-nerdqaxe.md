# NerdQAxe and NerdOCTAxe on SoloFury

The [setup tool](https://solofury.com/start/) prepares these settings for your model, your city and your address.

## Settings

Open the miner's web page (the IP address is on its screen) and go to **Settings → Stratum Settings**. Enter the main pool and the fallback, save and restart.

| Field | Main pool | Fallback |
|---|---|---|
| Host | `eu-bch.solofury.com` | `bch.solofury.com` |
| Port | `7070` | `7070` |
| User | `YOUR_BCH_ADDRESS.nerdqaxe1` | the same |
| Password | `x` | `x` |

The example is for Bitcoin Cash from Europe. Change the prefix for your location and the coin in the host name: see [endpoints](../reference/stratum-endpoints.md). Write the host **without** `stratum+tcp://`.

The pool sets the share difficulty by itself from your hashrate. To fix it, write `d=` and a whole number in the password, for example `d=50000`.

## How long does it take to find a block?

| Coin | NerdQAxe++, 4.8 TH/s | NerdOCTAxe, 9.6 TH/s |
|---|---|---|
| DGB | 8.1 days (12% per day) | 4 days (22% per day) |
| BCH2 | 8.2 days (12% per day) | 4.1 days (22% per day) |
| BC2 | 18 days (1 in 18 per day) | 8.9 days (11% per day) |
| XEC | 2.4 months (1 in 73 per day) | 36 days (1 in 37 per day) |
| BCH | 15 years (1 in 5,600 per day) | 7.6 years (1 in 2,800 per day) |
| BTC | 3,800 years (1 in 1,394,700 per day) | 1,900 years (1 in 697,400 per day) |

Average time to find one block, at the network difficulty of 25 December 2026. It is an average, not a deadline: you may find a block on the first day or never. Difficulty moves every day, a lot on the small chains: check today's figure in the [solo mining calculator](https://solofury.com/calculator/).

Solo mining gives no guaranteed return. No block, no reward.

## Stratum V2 and TLS

NerdQAxe firmware supports Stratum V2 from version 1.0.37 on BTC and BCH (not tested on eCash) and TLS from version 1.0.36. Ports and keys: [Stratum V2](../reference/stratum-endpoints.md#stratum-v2).

---

[← Back to README](../README.md)
