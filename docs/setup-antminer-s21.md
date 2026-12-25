# Antminer S21 on SoloFury

For S21, S21+, S21 Pro, S21 XP and hydro models. The [setup tool](https://solofury.com/start/) prepares these settings for your model, your city and your address.

## Settings

On stock Bitmain firmware go to **Miner Configuration → Pool Settings** (**Settings** on recent versions). Enter three pools, with the same worker name and password:

| Pool | Address |
|---|---|
| 1 | `stratum+tcp://eu-bch.solofury.com:7070` |
| 2 | `stratum+tcp://eu-bch.solofury.com:7071` |
| 3 | `stratum+tcp://bch.solofury.com:7070` |

- Worker: `YOUR_BCH_ADDRESS.s21-1`
- Password: `x`

The example is for Bitcoin Cash from Europe. Change the prefix for your location and the coin in the host name: see [endpoints](../reference/stratum-endpoints.md).

The pool sets the share difficulty by itself from your hashrate. To fix it, write `d=` and a whole number in the password, for example `d=50000`.

## How long does it take to find a block?

| Coin | S21, 200 TH/s | S21 Pro, 234 TH/s |
|---|---|---|
| DGB | 4.7 hours (99% per day) | 4 hours (> 99% per day) |
| BCH2 | 4.7 hours (99% per day) | 4 hours (> 99% per day) |
| BC2 | 10 hours (90% per day) | 8.8 hours (94% per day) |
| XEC | 1.7 days (44% per day) | 36 hours (49% per day) |
| BCH | 4.4 months (1 in 134 per day) | 3.8 months (1 in 115 per day) |
| BTC | 92 years (1 in 33,500 per day) | 78 years (1 in 28,600 per day) |

Average time to find one block, at the network difficulty of 25 December 2026. It is an average, not a deadline: you may find a block on the first day or never. Difficulty moves every day, a lot on the small chains: check today's figure in the [solo mining calculator](https://solofury.com/calculator/).

Solo mining gives no guaranteed return. No block, no reward.

## Other firmware

- **Braiins OS+:** **Configuration → Pools**. TLS from version 26.11, Stratum V2 from version 26.07 on BTC and BCH: the authority key goes at the end of the address, see [Stratum V2](../reference/stratum-endpoints.md#stratum-v2).
- **VNish and LuxOS:** same three pools, Stratum V1. LuxOS supports TLS; on VNish check your version.
- **Stock firmware:** Stratum V1 only, no TLS.

---

[← Back to README](../README.md)
