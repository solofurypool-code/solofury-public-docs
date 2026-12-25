# SoloFury stratum endpoints

*Updated 25 December 2026. 12 locations, 8 coins.*

Host: `[prefix]coin.solofury.com`. The setup tool at [solofury.com/start](https://solofury.com/start/) picks the best location for your city from measured times and writes the settings for your firmware.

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

## Ports, username and password

| Coin | Plain | TLS | Username (your address) | Password |
|---|---|---|---|---|
| Bitcoin (BTC) | 6060, 6061, 6062 | 16060, 16061, 16062 | `bc1…`, `1…`, `3…` | `x` |
| Bitcoin Cash (BCH) | 7070, 7071, 7072 | 17070, 17071, 17072 | CashAddr `bitcoincash:q…` or `q…` | `x` |
| DigiByte (SHA-256) (DGB) | 5050, 5051, 5052 | 15050, 15051, 15052 | `dgb1…`, `D…`, `S…` | `x` |
| Bitcoin II (BC2) | 8080, 8081, 8082 | 18080, 18081, 18082 | `bc1…`, `1…`, `3…` | `x` |
| Bitcoin Cash II (BCH2) | 8585, 8586, 8587 | 18585, 18586, 18587 | `bitcoincashii:q…` or `q…`, `1…`, `3…` (**not** `bc1…`) | `x` |
| eCash (XEC) | 9090, 9091, 9092 | 19090, 19091, 19092 | `ecash:q…` or `q…` | `x` |
| Litecoin + Dogecoin (Scrypt) | 6070, 6071, 6072 | 16070, 16071, 16072 | Litecoin: `ltc1q…`, `L…`, `M…` | `doge=` + your Dogecoin address |

Each coin has three ports on the same server. Use the second as backup, and as third pool choose **a different location**.

> **Litecoin + Dogecoin: set both addresses.** They are mined together by the same Scrypt miner on `ltc.solofury.com`. Without a Dogecoin address in the password, a Dogecoin block you find goes to the pool, not to you.

An address of another coin is refused when the miner connects.

## TLS

Add 10,000 to the port: 6060 becomes 16060. Scheme `stratum+tls://` (or the TLS switch in your firmware). Before using it, check that your firmware supports it. AxeOS has a TLS switch from version 2.13.

```
stratum+tls://eu-bch.solofury.com:17070
```

## Stratum V2

Available on **Bitcoin, Bitcoin Cash and eCash**, on the same hosts. The connection is encrypted and authenticated with a public key, **different for each coin**.

| Coin | Port | High-difficulty port (S21, S23) | Authority public key |
|---|---|---|---|
| BTC | 3333 | 3343 | `9cLif4sCxvAz7FBP7GPvYG8Mv586ZhdgNbn3f4PsrM56gboSZEp` |
| BCH | 7333 | 7343 | `9c5s3n4RzRrDhzMBr3iSJsUfreSLPGiHkQyyzJjYAVWK9YWaZf7` |
| XEC | 9333 | — | `9cJBcEDJtac95Z9AuVWgTybFDnHxf5XEzSscWUmbzCJDuuYimsX` |

| | Location | Bitcoin | Bitcoin Cash | eCash |
|---|---|---|---|---|
| 🇺🇸 | Chicago, USA | `btc.solofury.com` | `bch.solofury.com` | `xec.solofury.com` |
| 🇩🇪 | Nuremberg, Germany | `eu-btc.solofury.com` | `eu-bch.solofury.com` | `eu-xec.solofury.com` |
| 🇸🇬 | Singapore | `asia-btc.solofury.com` | `asia-bch.solofury.com` | `asia-xec.solofury.com` |
| 🇧🇷 | São Paulo, Brazil | `lat-btc.solofury.com` | `lat-bch.solofury.com` | `lat-xec.solofury.com` |
| 🇺🇸 | Seattle, USA | `pnw-btc.solofury.com` | `pnw-bch.solofury.com` | `pnw-xec.solofury.com` |
| 🇺🇸 | Dallas, USA | `tx-btc.solofury.com` | `tx-bch.solofury.com` | `tx-xec.solofury.com` |
| 🇺🇸 | Miami, USA | `mia-btc.solofury.com` | `mia-bch.solofury.com` | `mia-xec.solofury.com` |
| 🇬🇧 | London, UK | `uk-btc.solofury.com` | `uk-bch.solofury.com` | `uk-xec.solofury.com` |
| 🇯🇵 | Tokyo, Japan | `jp-btc.solofury.com` | `jp-bch.solofury.com` | `jp-xec.solofury.com` |
| 🇭🇰 | Hong Kong | `cn-btc.solofury.com` | `cn-bch.solofury.com` | `cn-xec.solofury.com` |
| 🇦🇺 | Sydney, Australia | `au-btc.solofury.com` | `au-bch.solofury.com` | `au-xec.solofury.com` |
| 🇦🇪 | Fujairah, UAE | `gulf-btc.solofury.com` | `gulf-bch.solofury.com` | `gulf-xec.solofury.com` |

- **AxeOS 2.14 or later (Bitaxe):** choose Stratum V2 in the pool settings, enter host and port without `stratum2+tcp://`, and the key in its own field.
- **NerdQAxe 1.0.37 or later:** same as above, on BTC and BCH. Not tested on eCash.
- **Braiins OS+ 26.07 or later:** the key goes at the end of the address. Not tested on eCash.

```
stratum2+tcp://eu-btc.solofury.com:3333/9cLif4sCxvAz7FBP7GPvYG8Mv586ZhdgNbn3f4PsrM56gboSZEp
```

Stock Bitmain, stock Whatsminer, VNish and LuxOS firmware use Stratum V1 only. A wrong or missing key can make the miner fall back to V1 without any error: check the protocol shown on your [miner page](https://solofury.com/miner/). If a V2 session keeps dropping, lower the MTU of the miner's network to 1400.

SoloFury builds the block templates; job declaration is not offered. Guide: [Stratum V2 on SoloFury](https://solofury.com/guides/stratum-v2-connect/).

## Backup pools: an example

```
Pool 1   stratum+tcp://eu-bch.solofury.com:7070     nearest location
Pool 2   stratum+tcp://eu-bch.solofury.com:7071     same location, second port
Pool 3   stratum+tcp://bch.solofury.com:7070        another location
```

## Full list

### 🇺🇸 Chicago, USA (pool server)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://btc.solofury.com:6060` |
| BCH | `stratum+tcp://bch.solofury.com:7070` |
| DGB | `stratum+tcp://dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://bch2.solofury.com:8585` |
| XEC | `stratum+tcp://xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://ltc.solofury.com:6070` |

### 🇩🇪 Nuremberg, Germany (pool server)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://eu-btc.solofury.com:6060` |
| BCH | `stratum+tcp://eu-bch.solofury.com:7070` |
| DGB | `stratum+tcp://eu-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://eu-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://eu-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://eu-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://eu-ltc.solofury.com:6070` |

### 🇸🇬 Singapore (pool server)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://asia-btc.solofury.com:6060` |
| BCH | `stratum+tcp://asia-bch.solofury.com:7070` |
| DGB | `stratum+tcp://asia-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://asia-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://asia-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://asia-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://asia-ltc.solofury.com:6070` |

### 🇧🇷 São Paulo, Brazil (pool server)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://lat-btc.solofury.com:6060` |
| BCH | `stratum+tcp://lat-bch.solofury.com:7070` |
| DGB | `stratum+tcp://lat-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://lat-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://lat-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://lat-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://lat-ltc.solofury.com:6070` |

### 🇺🇸 Seattle, USA (access point)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://pnw-btc.solofury.com:6060` |
| BCH | `stratum+tcp://pnw-bch.solofury.com:7070` |
| DGB | `stratum+tcp://pnw-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://pnw-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://pnw-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://pnw-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://pnw-ltc.solofury.com:6070` |

### 🇺🇸 Dallas, USA (access point)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://tx-btc.solofury.com:6060` |
| BCH | `stratum+tcp://tx-bch.solofury.com:7070` |
| DGB | `stratum+tcp://tx-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://tx-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://tx-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://tx-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://tx-ltc.solofury.com:6070` |

### 🇺🇸 Miami, USA (access point)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://mia-btc.solofury.com:6060` |
| BCH | `stratum+tcp://mia-bch.solofury.com:7070` |
| DGB | `stratum+tcp://mia-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://mia-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://mia-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://mia-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://mia-ltc.solofury.com:6070` |

### 🇬🇧 London, UK (access point)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://uk-btc.solofury.com:6060` |
| BCH | `stratum+tcp://uk-bch.solofury.com:7070` |
| DGB | `stratum+tcp://uk-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://uk-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://uk-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://uk-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://uk-ltc.solofury.com:6070` |

### 🇯🇵 Tokyo, Japan (access point)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://jp-btc.solofury.com:6060` |
| BCH | `stratum+tcp://jp-bch.solofury.com:7070` |
| DGB | `stratum+tcp://jp-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://jp-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://jp-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://jp-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://jp-ltc.solofury.com:6070` |

### 🇭🇰 Hong Kong (access point)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://cn-btc.solofury.com:6060` |
| BCH | `stratum+tcp://cn-bch.solofury.com:7070` |
| DGB | `stratum+tcp://cn-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://cn-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://cn-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://cn-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://cn-ltc.solofury.com:6070` |

### 🇦🇺 Sydney, Australia (access point)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://au-btc.solofury.com:6060` |
| BCH | `stratum+tcp://au-bch.solofury.com:7070` |
| DGB | `stratum+tcp://au-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://au-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://au-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://au-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://au-ltc.solofury.com:6070` |

### 🇦🇪 Fujairah, UAE (access point)

| Coin | Address |
|---|---|
| BTC | `stratum+tcp://gulf-btc.solofury.com:6060` |
| BCH | `stratum+tcp://gulf-bch.solofury.com:7070` |
| DGB | `stratum+tcp://gulf-dgb.solofury.com:5050` |
| BC2 | `stratum+tcp://gulf-bc2.solofury.com:8080` |
| BCH2 | `stratum+tcp://gulf-bch2.solofury.com:8585` |
| XEC | `stratum+tcp://gulf-xec.solofury.com:9090` |
| LTC + DOGE | `stratum+tcp://gulf-ltc.solofury.com:6070` |

---

[← Back to README](../README.md)
