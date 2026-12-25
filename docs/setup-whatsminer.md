# Whatsminer on SoloFury

For M30, M50, M60 and later models. The [setup tool](https://solofury.com/start/) prepares these settings for your model, your city and your address.

## Settings

Open the miner's web page and go to **Configuration → Miner Configuration** (or **Pools**). Enter three pools, with the same worker name and password:

| Pool | Address |
|---|---|
| 1 | `stratum+tcp://eu-bch.solofury.com:7070` |
| 2 | `stratum+tcp://eu-bch.solofury.com:7071` |
| 3 | `stratum+tcp://bch.solofury.com:7070` |

- Worker: `YOUR_BCH_ADDRESS.whatsminer1`
- Password: `x`

The example is for Bitcoin Cash from Europe. Change the prefix for your location and the coin in the host name: see [endpoints](../reference/stratum-endpoints.md).

Then **Save & Apply**: the miner resumes in about a minute. The pool sets the share difficulty by itself from your hashrate. To fix it, write `d=` and a whole number in the password, for example `d=50000`.

## How long does it take to find a block?

| Coin | M50, 118 TH/s | M60, 172 TH/s |
|---|---|---|
| DGB | 7.9 hours (95% per day) | 5.4 hours (99% per day) |
| BCH2 | 8 hours (95% per day) | 5.5 hours (99% per day) |
| BC2 | 17 hours (75% per day) | 12 hours (87% per day) |
| XEC | 3 days (29% per day) | 2 days (39% per day) |
| BCH | 7.5 months (1 in 227 per day) | 5.1 months (1 in 156 per day) |
| BTC | 155 years (1 in 56,700 per day) | 107 years (1 in 38,900 per day) |

Average time to find one block, at the network difficulty of 25 December 2026. It is an average, not a deadline: you may find a block on the first day or never. Difficulty moves every day, a lot on the small chains: check today's figure in the [solo mining calculator](https://solofury.com/calculator/).

Solo mining gives no guaranteed return. No block, no reward.

Stock Whatsminer firmware uses Stratum V1 only.

---

[← Back to README](../README.md)
