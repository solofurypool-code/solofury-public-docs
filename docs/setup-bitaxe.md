# Bitaxe on SoloFury

For Bitaxe Max, Ultra, Supra, Gamma and GT with AxeOS. The [setup tool](https://solofury.com/start/) prepares these settings for your model, your city and your address.

## Settings

Open the miner's web page (the IP address is on its screen) and go to **Pool** (**Settings** on older versions). Enter the main pool and the fallback, save and restart.

| Field | Main pool | Fallback |
|---|---|---|
| Host | `eu-bch.solofury.com` | `bch.solofury.com` |
| Port | `7070` | `7070` |
| User | `YOUR_BCH_ADDRESS.bitaxe1` | the same |
| Password | `x` | `x` |

The example is for Bitcoin Cash from Europe. Change the prefix for your location and the coin in the host name: see [endpoints](../reference/stratum-endpoints.md). Write the host **without** `stratum+tcp://`.

The pool sets the share difficulty by itself from your hashrate. To fix it, write `d=` and a whole number in the password, for example `d=50000`.

## How long does it take to find a block?

| Coin | Bitaxe Ultra, 0.5 TH/s | Bitaxe Gamma, 1.2 TH/s |
|---|---|---|
| DGB | 2.6 months (1 in 78 per day) | 32 days (1 in 33 per day) |
| BCH2 | 2.6 months (1 in 79 per day) | 33 days (1 in 33 per day) |
| BC2 | 5.6 months (1 in 171 per day) | 2.3 months (1 in 72 per day) |
| XEC | 23 months (1 in 697 per day) | 9.5 months (1 in 291 per day) |
| BCH | 147 years (1 in 53,500 per day) | 61 years (1 in 22,300 per day) |
| BTC | 36,700 years (1 in 13,389,600 per day) | 15,300 years (1 in 5,579,000 per day) |

Average time to find one block, at the network difficulty of 25 December 2026. It is an average, not a deadline: you may find a block on the first day or never. Difficulty moves every day, a lot on the small chains: check today's figure in the [solo mining calculator](https://solofury.com/calculator/).

Solo mining gives no guaranteed return. No block, no reward.

## Which coin?

On DigiByte the average for a Bitaxe is weeks, on Bitcoin thousands of years. In exchange, a DigiByte block is worth less than a dollar today. You decide which shot you prefer. A Bitaxe cannot mine Litecoin or Dogecoin: those need a Scrypt machine.

## Stratum V2 and TLS

AxeOS supports Stratum V2 from version 2.14 (BTC, BCH and XEC) and TLS from version 2.13. Ports and keys: [Stratum V2](../reference/stratum-endpoints.md#stratum-v2).

## Alerts

Open [@SoloFuryBot](https://t.me/SoloFuryBot) on Telegram and send your address: it tells you when you find a block and when the machine stops.

---

[← Back to README](../README.md)
