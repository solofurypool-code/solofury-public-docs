# Antminer S19 on SoloFury

For S19, S19 Pro, S19j Pro, S19k Pro and S19 XP. The [setup tool](https://solofury.com/start/) prepares these settings for your model, your city and your address.

## Settings

On stock Bitmain firmware go to **Miner Configuration → Pool Settings** (**Settings** on recent versions). Enter three pools, with the same worker name and password:

| Pool | Address |
|---|---|
| 1 | `stratum+tcp://eu-bch.solofury.com:7070` |
| 2 | `stratum+tcp://eu-bch.solofury.com:7071` |
| 3 | `stratum+tcp://bch.solofury.com:7070` |

- Worker: `YOUR_BCH_ADDRESS.s19-1`
- Password: `x`

The example is for Bitcoin Cash from Europe. Change the prefix for your location and the coin in the host name: see [endpoints](../reference/stratum-endpoints.md).

The pool sets the share difficulty by itself from your hashrate. To fix it, write `d=` and a whole number in the password, for example `d=50000`.

## How long does it take to find a block?

| Coin | S19j Pro, 104 TH/s | S19 XP, 140 TH/s |
|---|---|---|
| DGB | 9 hours (93% per day) | 6.7 hours (97% per day) |
| BCH2 | 9.1 hours (93% per day) | 6.7 hours (97% per day) |
| BC2 | 20 hours (70% per day) | 15 hours (81% per day) |
| XEC | 3.4 days (26% per day) | 2.5 days (33% per day) |
| BCH | 8.5 months (1 in 258 per day) | 6.3 months (1 in 192 per day) |
| BTC | 176 years (1 in 64,400 per day) | 131 years (1 in 47,800 per day) |

Average time to find one block, at the network difficulty of 25 December 2026. It is an average, not a deadline: you may find a block on the first day or never. Difficulty moves every day, a lot on the small chains: check today's figure in the [solo mining calculator](https://solofury.com/calculator/).

Solo mining gives no guaranteed return. No block, no reward.

## Other firmware

- **Braiins OS+:** **Configuration → Pools**. TLS from version 26.11, Stratum V2 from version 26.07 on BTC and BCH: the authority key goes at the end of the address, see [Stratum V2](../reference/stratum-endpoints.md#stratum-v2).
- **VNish and LuxOS:** same three pools, Stratum V1. LuxOS supports TLS; on VNish check your version.
- **Stock firmware:** Stratum V1 only, no TLS.

---

[← Back to README](../README.md)
