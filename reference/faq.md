# SoloFury FAQ

*Updated 27 December 2026.*

### What is a solo mining pool?
A solo mining pool gives your miner the work and sends the block to the network, but does not share rewards. If your machine finds the block, the reward is yours minus the fee. If it doesn't, you receive nothing.

### Is solo mining worth it?
Not as steady income: most small miners on Bitcoin will never find a block. It makes sense if you accept that risk in exchange for a whole block, or if you mine a chain where your hashrate has short average times. Compare the odds with your electricity cost first, in the [calculator](https://solofury.com/calculator/).

### How and when am I paid?
By the block itself. Its coinbase transaction pays 99% of the miner's reward to your address and 1% to the pool. There is no balance, no withdrawal and no minimum. The network makes the coins spendable after a number of confirmations: 100 on Bitcoin, 240 on Dogecoin.

### What does it cost?
1% of a block you find, and nothing otherwise.

### Which coins can I mine?
Eight. BTC, BCH, DGB, BC2, BCH2 and XEC with a SHA-256 miner; Litecoin and Dogecoin together with a Scrypt miner. The two types of machine are not interchangeable. The same SHA-256 miner can switch between the six SHA-256 coins by changing the pool address and the wallet.

### Can I mine Litecoin and Dogecoin together?
Yes, it is called merged mining: the same Scrypt work counts on both chains. Username: your Litecoin address. Password: `doge=` plus your Dogecoin address. **Without the Dogecoin address, a Dogecoin block goes to the pool.** With only a Dogecoin address as username, a Litecoin block goes to the pool.

### Can I mine Zcash?
Not yet. Zcash uses Equihash, which needs its own machines.

### Has SoloFury found any blocks?
**3,400 blocks** are in the public list of blocks found on SoloFury (count of 27 December 2026): 1,624 DigiByte, 1,015 Bitcoin Cash II, 364 eCash, 258 Bitcoin II and 139 Bitcoin Cash. **No Bitcoin, Litecoin or Dogecoin block yet.** The list contains the blocks that stayed on the chain and paid the miner's address, each with what the miner and the pool received: [list of blocks](https://solofury.com/blocks/), also as [CSV](https://solofury.com/blocks/solofury-blocks.csv) and [JSON](https://solofury.com/blocks/solofury-blocks.json).

### How can I check that a miner was really paid?
Open the block in an explorer of that chain and read its first transaction: it pays the miner's address and the 1% fee. Step by step, with real examples: [verify a block](../docs/verify-a-block.md).

### Which address format do I use?
| Coin | Accepted |
|---|---|
| BTC | `bc1…`, `1…`, `3…` |
| BCH | CashAddr `bitcoincash:q…` or `q…` |
| DGB | `dgb1…`, `D…`, `S…` |
| BC2 | `bc1…`, `1…`, `3…` |
| BCH2 | `bitcoincashii:q…` or `q…`, `1…`, `3…` (**not** `bc1…`) |
| XEC | `ecash:q…` or `q…` |
| LTC | `ltc1q…`, `L…`, `M…` (**not** the old `3…`: use the `M…` form of the same address) |
| DOGE | `D…`, `A…`, `9…` |

On Bitcoin Cash use the CashAddr format your wallet shows (`bitcoincash:q…`). The old `1…` format looks the same as a Bitcoin address, so it is easy to paste the wrong one.

### Do I need an account or my own node?
No. Your wallet address is your username and we run the nodes.

### What do I put as password?
`x`. For Litecoin + Dogecoin: `doge=` plus your Dogecoin address. To set a fixed share difficulty add `d=` and a whole number, for example `d=50000` (with Dogecoin: `doge=ADDRESS,d=50000`). It goes in the **password**, not in the username.

### My miner does not connect
1. Check host, port and coin: each coin has its own ports.
2. Check that the address belongs to that coin: a wrong one is refused at connection.
3. Try the second port, then another location.
4. Look at the [system status](https://solofury.com/system-status/).

### My hashrate looks different on your site
Your miner shows the last seconds; we compute it from the shares received, as an average. Wait an hour before judging. Few shares mean a jumpy number: the 24-hour average is the most reliable.

### Can I use rented hashrate?
Yes, from NiceHash and MiningRigRentals, with the same 1% fee. The rental is paid for whether or not a block arrives, and on small networks a large rental also pushes the difficulty up. See [rentals](../docs/setup-cgminer.md).

### How do I know if I found a block?
On your miner page, in the pool's block list, and on Telegram with [@SoloFuryBot](https://t.me/SoloFuryBot): it also tells you when a machine stops sending shares, when its yield drops below 80% or when rejected shares pass 2%.

### Who runs SoloFury, and what happens if it stops?
One person runs it, Rolando, from Europe. In solo mining we hold no balances, so blocks already paid stay in the miners' wallets. During an outage your miner does no work: set another of our locations as second choice and a different pool as third.

### What do you know about me?
Your wallet address, the names of your machines, the IP address they connect from and the work they send. No email and no name. Details: [privacy](https://solofury.com/privacy/).

---

[← Back to README](../README.md)
