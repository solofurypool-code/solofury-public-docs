# Antminer L7 and L9 on SoloFury: Litecoin + Dogecoin

One Scrypt miner works on Litecoin and Dogecoin at the same time, with the same hashes and one connection. Each block pays its own address. The [setup tool](https://solofury.com/start/) prepares these settings for your model, your city and your address.

## Settings

Open the miner's web page and go to **Settings** (or **Miner Configuration**). Enter three pools:

| Pool | Address |
|---|---|
| 1 | `stratum+tcp://eu-ltc.solofury.com:6070` |
| 2 | `stratum+tcp://eu-ltc.solofury.com:6071` |
| 3 | `stratum+tcp://ltc.solofury.com:6070` |

- Worker: `YOUR_LITECOIN_ADDRESS.l9-1`
- Password: `doge=YOUR_DOGECOIN_ADDRESS`

**The password must be the same in all three pools.** Without the Dogecoin address, a Dogecoin block you find goes to the pool, not to you.

Litecoin addresses: `ltc1q…`, `L…`, `M…`. The old `3…` form is refused: use the `M…` form of the same address. Dogecoin addresses: `D…`, `A…`, `9…`.

The example is for Europe. Other locations: [endpoints](../reference/stratum-endpoints.md). Goldshell and other Scrypt machines use the same values, often with host and port in separate fields.

## How long does it take to find a block?

| Coin | L7, 9.5 GH/s | L9, 16 GH/s |
|---|---|---|
| LTC | 13 months (1 in 401 per day) | 7.8 months (1 in 239 per day) |
| DOGE | 6 months (1 in 182 per day) | 3.5 months (1 in 108 per day) |

Average time to find one block, at the network difficulty of 25 December 2026. It is an average, not a deadline: you may find a block on the first day or never. Difficulty moves every day, a lot on the small chains: check today's figure in the [solo mining calculator](https://solofury.com/calculator/).

Solo mining gives no guaranteed return. No block, no reward. No Litecoin or Dogecoin block has been found on SoloFury yet, as of 25 December 2026.

More: [solofury.com/ltc](https://solofury.com/ltc/)

---

[← Back to README](../README.md)
