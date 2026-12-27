# How to verify a solo mining block and its payment

*Updated 27 December 2026.*

You can check who was paid by any SoloFury block without asking us. The first transaction of a block, the coinbase, creates the reward and lists every address that receives it. On a SoloFury block it pays the miner's address and the 1% pool fee.

## Check one block in four steps

1. Open the [list of blocks](https://solofury.com/blocks/) and pick one. Note its coin, height and hash.
2. Open the same height in an explorer of that chain that isn't ours.
3. Compare the hash. If it matches, the block is still on the chain.
4. Open the first transaction and read its outputs: the miner's amount and the pool fee.

The fee is correct when it is 1% of the two amounts added together, rounded down.

## Three real examples

| Block | To the miner | To the pool | Fee |
|---|---|---|---|
| [DigiByte 24,797,916](https://solofury.com/block-info/dgb/block/24797916/) | 240.00306772 DGB | 2.42427341 DGB | 1% |
| [Bitcoin Cash 983,435](https://solofury.com/block-info/bch/block/983435/) | 3.09380453 BCH | 0.03125055 BCH | 1% |
| [eCash 981,695](https://solofury.com/block-info/xec/block/981695/) | 1,794,532.79 XEC | 18,126.59 XEC | 1% |

The DigiByte payment on [DigiExplorer](https://digiexplorer.info/tx/56d05b65ec36b6c9220edd9e1db2b2cdfe1a12694c93353375de9a07eed069bc), an explorer that isn't ours.

**eCash is different.** The protocol takes its share first and the miner receives 58% of the block. The 1% fee applies to that part, not to the whole block. From 9 May to 30 July 2026 the eCash fee was 0%.

## Check the fee on every block at once

[`scripts/check-blocks.py`](../scripts/check-blocks.py) downloads the public list and recomputes the fee of each block. It needs Python 3 and nothing else:

```
python3 scripts/check-blocks.py
```

On 27 December 2026 the list had 3,400 blocks and the fee matched on all of them. The script checks our arithmetic, not the blockchain: to be sure a block exists, use the four steps above.

## What is in the list, and what isn't

The list contains blocks that stayed on the chain and paid the miner's address. A block that does not meet both conditions is not counted. There is no Bitcoin, Litecoin or Dogecoin block yet.

Data: [CSV](https://solofury.com/blocks/solofury-blocks.csv) · [JSON](https://solofury.com/blocks/solofury-blocks.json)

## Check the payment before you find a block

Some miners show the coinbase they are working on. AxeOS decodes it since version 2.13, also on Stratum V1. With Stratum V2 use an extended channel: a standard channel carries only the header, so the miner cannot read the outputs. Settings: [Stratum V2](../reference/stratum-endpoints.md#stratum-v2).

---

[← Back to README](../README.md)
