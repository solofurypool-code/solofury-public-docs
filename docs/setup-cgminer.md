# Rentals and test software on SoloFury

## Rented hashrate (NiceHash, MiningRigRentals)

The [setup tool](https://solofury.com/start/?hw=Rental) prepares host, port, username and password, with the right difficulty for the hashrate you rent.

| | NiceHash | MiningRigRentals |
|---|---|---|
| Algorithm | SHA256AsicBoost, or Scrypt | SHA256 AsicBoost, or Scrypt |
| Address | host and port in separate fields, without `stratum+tcp://` | full address with the port in the **Host** field |
| Username | your address, a dot, a name | the same |
| Password | the one the setup tool gives you, with `d=` | the same |

NiceHash refuses a pool whose difficulty is too low: keep `d=` in the password. MiningRigRentals asks for at least two pools.

A rental can end with no blocks. Check the odds for that hashrate and that duration first, and spend only what you can afford to lose. On small networks a large rental also pushes the difficulty up.

## cgminer, bfgminer, cpuminer

Useful to test a connection, not to find blocks.

```bash
cgminer -o stratum+tcp://bch.solofury.com:7070 -u YOUR_BCH_ADDRESS.test -p x
minerd -a sha256d -o stratum+tcp://bch.solofury.com:7070 -u YOUR_BCH_ADDRESS.test -p x
```

## For developers

Stratum V1 with `mining.configure` and version rolling (AsicBoost), automatic share difficulty, `d=` in the password for a fixed one. TLS on every coin, Stratum V2 on BTC, BCH and XEC. Details: [endpoints](../reference/stratum-endpoints.md).

---

[← Back to README](../README.md)
