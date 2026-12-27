# SoloFury: non-custodial solo mining pool for 8 coins

**SoloFury is a non-custodial solo mining pool for Bitcoin, Bitcoin Cash, DigiByte, Bitcoin II, Bitcoin Cash II, eCash and Litecoin + Dogecoin.** If your miner finds a block, 99% of the miner's reward is paid to your wallet by the block itself. The other 1% is the pool fee. No registration, no balance, no withdrawal.

[Website](https://solofury.com) · [Set up your miner](https://solofury.com/start/) · [Live pool](https://solofury.com/pool/) · [Calculator](https://solofury.com/calculator/) · [API](https://solofury.com/api-docs/)

*Updated 27 December 2026.*

| | |
|---|---|
| **Coins** | BTC, BCH, DGB, BC2, BCH2, XEC (SHA-256) · LTC + DOGE (Scrypt, merged mining) |
| **Fee** | 1%, only on a block you find |
| **Payment** | In the coinbase transaction of the block, straight to your address |
| **Account, email, minimum payout** | None |
| **Connections** | Stratum V1 and TLS on every coin · Stratum V2 on BTC, BCH and XEC |
| **Locations** | 12: four pool servers (USA, Germany, Singapore, São Paulo) and eight access points |
| **Nodes** | Our own full nodes on the pool servers |
| **Online since** | January 2026 (project started in 2024) |

## When SoloFury fits, and when it does not

**It fits if you want to:**
- mine alone and keep a whole block, knowing that you may never find one
- use one pool for several coins: a SHA-256 miner can switch between six, a Scrypt miner works on Litecoin and Dogecoin together
- be paid by the block itself, with no account and no balance left at the pool
- connect with Stratum V2 on Bitcoin, Bitcoin Cash or eCash

**It does not fit if you want to:**
- receive a small, regular payment: use a pool that shares rewards
- choose the transactions of your block with your own template (Job Declaration): we build the template
- mine a coin that is not in the table, such as Zcash or Monero

## How many blocks has SoloFury found?

**3,400 blocks** are in the public list of blocks found on SoloFury (count of 27 December 2026): 1,624 DigiByte, 1,015 Bitcoin Cash II, 364 eCash, 258 Bitcoin II and 139 Bitcoin Cash. **No Bitcoin, Litecoin or Dogecoin block yet.** The list contains the blocks that stayed on the chain and paid the miner's address, each with what the miner and the pool received: [list of blocks](https://solofury.com/blocks/), also as [CSV](https://solofury.com/blocks/solofury-blocks.csv) and [JSON](https://solofury.com/blocks/solofury-blocks.json).

Solo mining gives no guaranteed return. No block, no reward.

## How do I connect my miner?

1. Get an address for the coin you want to mine, with keys that only you hold.
2. Enter this in your miner, or let the [setup tool](https://solofury.com/start/) write it for you:

```
URL        stratum+tcp://bch.solofury.com:7070
Username   YOUR_BCH_ADDRESS.worker1
Password   x
```

3. Follow your machine live on your [miner page](https://solofury.com/miner/): paste your address, no login.

For a location near you, put its prefix in front: `eu-bch.solofury.com`, `asia-bch.solofury.com`, `jp-bch.solofury.com`.

## Ports, username and password

Host: `[prefix]coin.solofury.com`, for example `btc.solofury.com` or `eu-dgb.solofury.com`.

| Coin | Plain | TLS | Username (your address) | Password |
|---|---|---|---|---|
| Bitcoin (BTC) | 6060, 6061, 6062 | 16060, 16061, 16062 | `bc1…`, `1…`, `3…` | `x` |
| Bitcoin Cash (BCH) | 7070, 7071, 7072 | 17070, 17071, 17072 | CashAddr `bitcoincash:q…` or `q…` | `x` |
| DigiByte (SHA-256) (DGB) | 5050, 5051, 5052 | 15050, 15051, 15052 | `dgb1…`, `D…`, `S…` | `x` |
| Bitcoin II (BC2) | 8080, 8081, 8082 | 18080, 18081, 18082 | `bc1…`, `1…`, `3…` | `x` |
| Bitcoin Cash II (BCH2) | 8585, 8586, 8587 | 18585, 18586, 18587 | `bitcoincashii:q…` or `q…`, `1…`, `3…` (**not** `bc1…`) | `x` |
| eCash (XEC) | 9090, 9091, 9092 | 19090, 19091, 19092 | `ecash:q…` or `q…` | `x` |
| Litecoin + Dogecoin (Scrypt) | 6070, 6071, 6072 | 16070, 16071, 16072 | Litecoin: `ltc1q…`, `L…`, `M…` | `doge=` + your Dogecoin address |

> **Litecoin + Dogecoin: set both addresses.** They are mined together by the same Scrypt miner on `ltc.solofury.com`. Without a Dogecoin address in the password, a Dogecoin block you find goes to the pool, not to you.

Zcash (ZEC) cannot be mined on SoloFury yet.

## Locations

| | Location | Prefix | Type | Best for |
|---|---|---|---|---|
| 🇺🇸 | Chicago, USA | none | pool server | USA, Canada (also `us-`) |
| 🇩🇪 | Nuremberg, Germany | `eu-` | pool server | Europe, Russia, Turkey (also `me-` and `afr-` for the Middle East and Africa) |
| 🇸🇬 | Singapore | `asia-` | pool server | Southeast Asia, India, Korea (also `kr-`) |
| 🇧🇷 | São Paulo, Brazil | `lat-` | pool server | South America |
| 🇺🇸 | Seattle, USA | `pnw-` | access point | US West, western Canada |
| 🇺🇸 | Dallas, USA | `tx-` | access point | US South, Mexico |
| 🇺🇸 | Miami, USA | `mia-` | access point | US South-East, Caribbean |
| 🇬🇧 | London, UK | `uk-` | access point | United Kingdom, Ireland |
| 🇯🇵 | Tokyo, Japan | `jp-` | access point | Japan |
| 🇭🇰 | Hong Kong | `cn-` | access point | China, Taiwan (also `tw-`) |
| 🇦🇺 | Sydney, Australia | `au-` | access point | Australia, New Zealand |
| 🇦🇪 | Fujairah, UAE | `gulf-` | access point | UAE, Qatar, Oman, Bahrain |

## How long does it take to find a block?

| Coin | Bitaxe, 1.2 TH/s | Antminer S21, 200 TH/s |
|---|---|---|
| DGB | 32 days (1 in 33 per day) | 4.7 hours (99% per day) |
| BCH2 | 33 days (1 in 33 per day) | 4.7 hours (99% per day) |
| BC2 | 2.3 months (1 in 72 per day) | 10 hours (90% per day) |
| XEC | 9.5 months (1 in 291 per day) | 1.7 days (44% per day) |
| BCH | 61 years (1 in 22,300 per day) | 4.4 months (1 in 134 per day) |
| BTC | 15,300 years (1 in 5,579,000 per day) | 92 years (1 in 33,500 per day) |

| Coin | Antminer L7, 9.5 GH/s | Antminer L9, 16 GH/s |
|---|---|---|
| LTC | 13 months (1 in 401 per day) | 7.8 months (1 in 239 per day) |
| DOGE | 6 months (1 in 182 per day) | 3.5 months (1 in 108 per day) |

Average time to find one block, at the network difficulty of 25 December 2026. It is an average, not a deadline: you may find a block on the first day or never. Difficulty moves every day, a lot on the small chains: check today's figure in the [solo mining calculator](https://solofury.com/calculator/).

## How do I check that a block was paid?

Open any block found on SoloFury in an explorer of that chain and read its first transaction, the coinbase. It pays the miner and the pool fee. A real example, DigiByte block 24,797,916:

| Output | Amount |
|---|---|
| The miner | 240.00306772 DGB (99%) |
| SoloFury | 2.42427341 DGB (1%) |

Step by step, with a script for the whole list: [verify a block](docs/verify-a-block.md). [See it on DigiExplorer](https://digiexplorer.info/tx/56d05b65ec36b6c9220edd9e1db2b2cdfe1a12694c93353375de9a07eed069bc), an explorer that isn't ours. On eCash the protocol gives the miner 58% of the block, and the 1% fee applies to that share.

## Documentation

- [Stratum endpoints](reference/stratum-endpoints.md): hosts, ports, TLS and Stratum V2
- [FAQ](reference/faq.md)
- [Verify a block and its payment](docs/verify-a-block.md)
- [API reference](reference/api-reference.md)
- Setup: [Bitaxe](docs/setup-bitaxe.md) · [NerdQAxe and NerdOCTAxe](docs/setup-nerdqaxe.md) · [Antminer S21](docs/setup-antminer-s21.md) · [Antminer S19](docs/setup-antminer-s19.md) · [Antminer L7 and L9](docs/setup-antminer-l7-l9.md) · [Whatsminer](docs/setup-whatsminer.md) · [Rentals and test software](docs/setup-cgminer.md)
- [Connection test script](scripts/test-stratum-connection.sh)

## Who runs it

SoloFury is run by one person, Rolando, from Europe. Contact: [solofury.com/contact](https://solofury.com/contact/) · [@SoloFuryPool on X](https://x.com/SoloFuryPool) · alerts: [@SoloFuryBot on Telegram](https://t.me/SoloFuryBot).

Licence of this documentation: [MIT](LICENSE).
