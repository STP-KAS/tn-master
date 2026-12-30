# Draft 03: Mined KAS → Kaspa Dollar (No-Freeze Hard Money) & Hardware Decentralization

> **Experimental. We are just trying this.** This is a draft, a random idea that popped up in stp's mind, logged openly so we can study it, even if it is delusional or unrealistic. It is a starting point. It is not finished research, not a peer-reviewed paper, not financial advice, and not a claim about what Kaspa core or any third party will ship. tKAS has no value. Testnet work stays on testnet.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.
>
> **Certainty on this page: C** — opinion, draft idea, or open question — unless a sentence names a public source. [Disclaimer](../../DISCLAIMER.md) · [Index](README.md)

Logged 27 Dec 2026 from the morning voice note. This note is about mainnet KAS as a mined asset in the world, and about Kaspa Dollar as published by its authors. It is not a plan for this desk to mine mainnet, and it is not our classroom K Dollar.

## Premise

Miners get KAS. As the block subsidy winds down, that KAS stays worth mining only if a structural fee market is paying them too ([Draft 01](01-structural-fee-market-and-miner-incentives.md)). Once a miner has the coin, three ordinary choices exist: hold it, sell it, or convert some of it into a dollar unit.

The dollar unit in this sketch is Kaspa Dollar (KSD), as led by Alexander Säfström ([@asaefstroem](https://x.com/asaefstroem)): a decentralized, overcollateralized token on Kaspa L1, backed by KAS locked in covenant vaults. Their pages say there is no company, no bank, and no freeze switch ([how it works](https://kaspadollar.com/how-it-works)). The working paper is *"KSD: A Dollar Token on Kaspa L1 Backed by KAS and Its Miners"*, and it says it awaits peer review and that parameters can change ([whitepaper](https://kaspadollar.com/whitepaper)). Säfström is a Kaspa core contributor and the author of KIP-16 (zero-knowledge proof opcodes). The project states protocol-level support from core developers Michael Sutton and Ori Newman. Support is not a shipment date. KSD is not live as money we can hold.

The appeal stp wants studied is narrow and human: a slice of net worth that sits outside a bank's freeze switch and outside a custodial KYC rail, in a unit that spends like a dollar, while the miner keeps the KAS upside on the collateral they did not have to sell. That is the published shape of a 250% vault (2.50 dollars of KAS locked per 1.00 KSD minted). It is also a leveraged long on KAS with a liquidation rule. Both sentences are true. The second one is the pushback.

Preliminary parameters, their labels, subject to change ([how it works](https://kaspadollar.com/how-it-works)):

- At least 250% collateral to mint.
- From 200% to 250%, the vault is safe from liquidation and cannot mint more.
- Below 200%, anyone can liquidate part of the vault, over their P2P gossip layer (Stroemnet), to restore 200%.
- With no liquidation at all, KAS can fall 60% from a fresh 250% mint before that KSD is unbacked.

A fundraiser target of 5,000,000 KAS closes at the last second of 1 Jan 2027 UTC (23h 59m 59s), and is described as refunded if the target is unmet. Donors should read their own terms. This desk is not in that raise.

## Track A — commercial ASICs

Kaspa's proof of work is kHeavyHash. Commercial ASIC miners for it are on the market today, including machines from Bitmain, IceRiver, and others. They are the efficient way to turn power into hashrate. They are also a concentrated supply chain: a few vendors design the chip, book the fab, and decide who gets the next batch and at what price.

What this track should record, from vendor sheets and from independent teardowns, not from our imagination:

- Hash per watt, as published, and whether anyone has reproduced it on a meter.
- Who can buy the machine, in which countries, and how long the queue is.
- What breaks when a vendor stops a model: firmware, pools, parts.
- How much of current hashrate sits in machines from the top one or two vendors. We have not counted that for this note.

Efficiency here is the honest baseline. Any open design in Track B is compared with these machines, in hash per watt and in watts on the wall. A comparison that skips the commercial number is a brochure.

## Track B — open and do-it-yourself hardware

The question stp wants on the table, in the same study as Track A: can an ordinary person buy off-the-shelf or openly documented parts, assemble a miner, and run it?

The pieces of that question, each one still open:

- **Software.** Open miners for kHeavyHash already exist as programs. Software is the easy half. It does not decentralize the chip.
- **FPGA.** A person can, in principle, put kHeavyHash on an FPGA board bought on the open market. The expectation we are willing to write down, as **C**, is that hash per watt loses badly to a current commercial ASIC. The study has to measure a real board against a real ASIC on the same power meter before anyone says otherwise. We have not done that measurement.
- **A home-built ASIC.** Buying a packaged miner is Track A. Buying silicon, a board, a power supply, and assembling them is a different trade: minimum order, test gear, yield, and firmware. An ASIC chiplet or a small open die does not become a miner because the datasheet is public. For a person with a bench and a weekend, this is likely the wrong job if the goal is to match Bitmain or IceRiver on watts. It might still be the right research job if the goal is "could a second source exist at all".
- **Two goals that must stay separate.** One goal is sovereignty: a person accepts worse hash per watt so that no vendor can refuse them a machine. The other goal is competing in a pool, where worse hash per watt means they pay the power and someone else takes the coin. A machine that serves the first goal can still fail the second. The study should score both, and should say which score it is talking about.

We do not mine mainnet for profit as part of this desk ([STANDING-RULES.md](../STANDING-RULES.md)). A later bench of a machine, if we ever do one, is a hardware measurement the owner already runs for themselves, or a test setup. It is not a campaign of mainnet hash, and this note is not a shopping list.

## How the two halves meet

Track A and Track B decide who is able to receive mined KAS without asking a manufacturer for permission. The KSD half decides what that person can do with the coin besides sell it on an exchange that can freeze the account. A concentrated ASIC supply and a dollar unit with a freeze switch fail the same human test, in different rooms. KSD's published answer to the second room is "no freeze switch", enforced by the covenant rather than by a company promise. Track B's answer to the first room is still a question.

Holding KAS already sits outside a bank. Converting it to KSD adds a dollar claim and adds covenant risk, oracle risk, and liquidation. [Draft 04](04-kaspa-dollar-minting-timing-and-locked-collateral-pool.md) is about when that conversion is even a sane moment. [Draft 06](06-project-staghunt-oxford-union-and-price-psychology.md) records stp's point that a holder who is underwater realizes a loss by spending or converting the bag they already have.

## What could break / honest pushback

- "No-freeze hard money" is their design goal. The paper is explicit that it is a working document and that parameters can change. Treating today's 250% and 200% as permanent law will age badly.
- A 250% vault is a loan against KAS. The miner who wanted "hard money outside KYC" may have built a leveraged position that a 20% drop can put into liquidation. From a fresh mint at 250%, their own page says KAS has to fall 20% before liquidation opens. That is the trade. It should be in the first paragraph of any future explainer, which is why it is in this one.
- Stated support from named core developers is not a mainnet activation, not a wallet integration, and not a promise that the covenant is bug-free. This desk has not run their covenant.
- Our classroom K Dollar on sixpack.wtf is a testnet invoice. It is a different object. It must not be cited as evidence that KSD works.
- Track B can become a romantic dead end. If every open build is several times thirstier per hash than a KS-class ASIC, "anyone can mine" is true in the way "anyone can fab a CPU" is true. The study should be willing to conclude that commercial silicon won the efficiency race and that the remaining decentralization question is vendor diversity and second-source silicon, not a soldering iron.
- We have not verified current Bitmain or IceRiver model numbers, prices, or watts in this pass. Naming the vendors is the voice note. The data sheet pass is still to do.
- Price psychology can erase the "convert mined KAS" path for anyone who bought higher and is sitting on a loss. Freshly mined coins are a different cost basis from an old bag. The note has to keep those holders apart. See [Draft 06](06-project-staghunt-oxford-union-and-price-psychology.md).

## Open questions

- What share of advertised Kaspa ASIC hash per watt survives a wall-power measurement, and how many vendors does the top of that list actually have?
- Is there an FPGA or open-silicon design whose hash per watt is close enough that a home miner would run it for sovereignty, and what electricity price makes that a hobby rather than a furnace?
- For a miner who wants a dollar slice: how much of a freshly mined coin, at 250% collateral, survives a 20% and a 60% KAS drop under their published liquidation rule? Arithmetic on their parameters, not a simulation we have run. [Draft 04](04-kaspa-dollar-minting-timing-and-locked-collateral-pool.md) takes the timing half of that question.

## Sources

- [Kaspa Dollar — how it works](https://kaspadollar.com/how-it-works)
- [KSD working paper](https://kaspadollar.com/whitepaper)
- [kaspadollar.com](https://kaspadollar.com) · [@KaspaDollar](https://x.com/KaspaDollar) · [@asaefstroem](https://x.com/asaefstroem)
- Fee context: [Draft 01](01-structural-fee-market-and-miner-incentives.md)
- [Disclaimer](../../DISCLAIMER.md)
