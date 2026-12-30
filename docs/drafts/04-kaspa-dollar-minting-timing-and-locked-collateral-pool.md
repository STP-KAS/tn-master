# Draft 04: Kaspa Dollar Minting Timing & Locked Starting Collateral Pool

> **Experimental. We are just trying this.** This is a draft, a random idea that popped up in stp's mind, logged openly so we can study it, even if it is delusional or unrealistic. It is a starting point. It is not finished research, not a peer-reviewed paper, not financial advice, and not a claim about what Kaspa core or any third party will ship. tKAS has no value. Testnet work stays on testnet.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.
>
> **Certainty on this page: C** — opinion, draft idea, or open question — unless a sentence names a public source. [Disclaimer](../../DISCLAIMER.md) · [Index](README.md)

Logged 27 Dec 2026 from the morning voice note. The question is when a design this overcollateralized should mint, and whether a locked pile of KAS on day one does any real cushioning. We did not mint anything. Their covenant is theirs.

## Premise

Kaspa Dollar's preliminary vault rule is strong on paper: 250% collateral to mint (2.50 dollars of KAS per 1.00 KSD), no new minting between 200% and 250%, and below 200% anyone can liquidate part of that vault back toward 200%. With zero liquidation, a vault opened at 250% is unbacked only after KAS falls 60%. Alexander Säfström ([@asaefstroem](https://x.com/asaefstroem)) leads the design. The working paper says the parameters can change ([whitepaper](https://kaspadollar.com/whitepaper), [how it works](https://kaspadollar.com/how-it-works)). Michael Sutton and Ori Newman are named by the project as giving protocol-level support. That is support for a design, not a statement that the design is live.

Even a careful ratio has a clock. Minting into a depressed KAS market and minting into a bull run are different experiments. stp's question is which clock the first KSD should be born on.

Their own public schedule, as this desk wrote it down from their pages on 24 Dec 2026, closes a 5,000,000 KAS fundraiser at the last second of 1 Jan 2027 UTC (23h 59m 59s, refunded if unmet), points at a testnet around April 2027, and names 1 Sep 2027 as a minting date after an audit and a 30-day launch gate. A 24 Nov 2026 use-of-funds note from the project says donors get no tokens, no equity, no return, and no guarantees. Schedules move. We are not treating September 2027 as our date. The timing question in this draft is about market regime, and it still matters on whatever day they pick.

## Two regimes

**KAS depressed, or simply low.** Collateral is cheap in dollar terms: 2.50 dollars of KAS is a smaller pile of hope and a larger pile of coins. Speculative leverage in the wider crypto market is usually quieter, so a mint here is less likely to be a crowd leveraging a top. The same quiet has a cost. Books are thinner, so a miner-voted price and a liquidation both have less meat to trade against. And a holder who bought much higher realizes a loss by locking the bag into a vault, unless they buy fresh KAS for the purpose. That holder psychology is stp's point in [Draft 06](06-project-staghunt-oxford-union-and-price-psychology.md). Freshly mined coins ([Draft 03](03-mined-kas-to-kaspa-dollar-and-hardware-decentralization.md)) are a cleaner cost basis than an old underwater bag. The study should split those two mints instead of saying "the market" did one thing.

From their arithmetic, a vault opened at the 250% minimum is 20% of KAS price away from the 200% liquidation line. In a market that is already weak, that 20% can be a grind rather than a crash, and it can also be the next leg down. We do not know which. Certainty **C**.

**A broad bull run.** Collateral marks high. It feels easy to mint a lot of KSD against KAS that just went up, and the dollar proceeds feel like free spending power. The cohort that minted near a local high is exactly the cohort a drawdown liquidates together. Their rule lets anyone repay KSD and take KAS from a vault under 200%, via Stroemnet gossip, to restore 200%. If many vaults cross 200% in the same move, liquidators all need to sell or redeploy the KAS they just seized, into the same falling market. That is the cascade shape. A 60% "unbacked" cushion assumes nobody liquidates and assumes the vault was minted at 250%, not that the system as a whole is fine in a bull-market drawdown. A vault that minted and then watched KAS rise is safer. A vault that minted at the high and added nothing is the fragile one.

Their pages, as we recorded them on 24 Dec 2026 on [the rails note](https://sixpack.wtf/rails-why.html), also describe a miner oracle: a short vote in the coinbase, a median over a recent window of blocks, a stored price that may move at most 25% an hour, and a rule that minting, liquidating, and redeeming stop if no fresh price is posted for 30 minutes, while adding KAS, repaying, and closing continue. We have not re-verified those oracle details today. If that bound is still the design, a spot crash can outrun the stored price. Liquidations then wait on an oracle that is deliberately slow. Sometimes that delay protects vaults from a wick. Sometimes it means the vault is already deep under 200% when liquidation is finally allowed. The study has to treat the oracle speed as part of the timing question, not as a footnote.

## A locked starting pool

The second idea: on day one, lock a starting pool of KAS as untouchable collateral, in a covenant vault or wallet that cannot move, so early volatility has a buffer underneath it.

Here is how that idea meets the vault they actually specified.

KSD collateral, in the published design, is per vault. Liquidation restores the vault that went under 200%, by letting someone repay that vault's KSD and receive that vault's KAS. A second pile of KAS, sitting in another output, does not raise this vault's ratio. It does not pay the liquidator. It is not automatically social insurance.

If "cannot move" is literal, the pool cannot be drawn when a vault is in trouble. It can be pointed at in a diagram. It cannot fill a hole. Collateral that is forbidden to spend is not a cushion. It is a monument.

A pool that can cushion needs a spend rule narrow enough to write in a covenant: who may draw it, on what proof that system health is actually bad, how much, and what happens to the KSD or the bad vault in return. That rule is a new mechanism. It is not in the preliminary how-it-works page we are reading. Designing it badly recreates the freeze switch under another name, especially if an admin key can decide the pool is "for emergencies" and then use it. Their stated goal is no company and no freeze switch. A buffer with an operator is a company-shaped object. A buffer with no spend path cannot help. The honest middle is a covenant with no admin and with a spend path that only fires on a public condition. We have not written that covenant, and we are not asking them to adopt one.

Who would fund the pool is also open. The fundraiser KAS has a published use, and the November 2026 note told donors they get nothing back. Parking donor KAS in a permanent lock may disagree with the deliverables they were shown. We have not line-checked the current fund terms for this draft. The raise is not assumed to be the buffer.

The oracle still sits in front of any of this. A KAS pile denominated into dollars only helps while a price is being posted. If liquidation is paused because the price is stale, the pool's dollars-of-backing number is stale too.

## What we would actually study

On paper, before anyone touches a live covenant:

- A one-page arithmetic sheet: mint at 250%, mark the 200% line and the 100% line, and show the KAS move that hits each. Their pages already contain this. We would recompute it and show the work.
- The same sheet for a vault opened at 250% and then marked up 50% and 100%, so the bull-run cohort and the already-in-profit cohort are different rows.
- A cascade sketch: N vaults cross 200% in one oracle update, liquidators receive KAS, and we ask what they do with it. Qualitative unless we have order-book data we are willing to cite.
- A buffer truth table: cannot spend; can spend to a liquidator; can spend only to buy and burn KSD; has an admin key. For each row, say whether a single vault's ratio changes. The "cannot spend" row should come out as no help to any vault. If we cannot make that sentence clear, the idea is not ready.

Any later prototype stays on testnet with worthless tKAS, in our own classroom covenants, and it is labeled a classroom. It is not Kaspa Dollar. We do not deploy against their fundraiser, and we do not stress mainnet.

## What could break / honest pushback

- This draft is tempted to time the market. "Wait until KAS is cheap" and "do not mint into a blow-off top" can both be argued from the same fear. Cheap collateral and a cascade-prone top are both real. The sharper constraint we actually have words for is holder psychology in [Draft 06](06-project-staghunt-oxford-union-and-price-psychology.md): people who are at a loss do not volunteer to realize it. That is a reason minting may find few takers in a depressed market. It is not a theorem that says the bull run is safe.
- Launching only near an all-time high manufactures the fragile cohort on purpose. Launching only in a depression may mint so little that there is no market to be stable. A thin KSD market with a perfect collateral ratio is still a thin market.
- The 60% figure is an unsold story if readers hear it as "the system can eat a 60% crash". It is "one vault, opened at 250%, with nobody liquidating, reaches par backing after a 60% drop". Liquidation is designed to happen earlier, at 200%.
- A locked pool that we describe as untouchable will be repeated as "insured" by someone else. This note's job is to make that repetition false. Untouchable means it cannot help.
- Oracle assumptions above are from their pages and from our 24 Dec 2026 reading. If they have changed the vote window or the hourly bound, the cascade paragraph has to be rewritten. We should re-read [how it works](https://kaspadollar.com/how-it-works) on the day anyone relies on it.
- Nothing here is a request that Kaspa Dollar change its launch date, its ratios, or its fundraiser.

## Open questions

- Do their current pages still say 25% per hour and a 30-minute stale pause? Re-read before citing those as live.
- Is there any shared backstop already in the working paper that we failed to put in this note? The how-it-works page we used is per-vault. A second reading of the whitepaper, with that question in hand, is the next pass.
- What KAS price path, drawn as a scenario and not a forecast, produces the most simultaneous 200% crossings in a simple vault cohort? Uncomputed.

## Sources

- [How it works](https://kaspadollar.com/how-it-works)
- [Working paper](https://kaspadollar.com/whitepaper)
- [kaspadollar.com](https://kaspadollar.com) · [@KaspaDollar](https://x.com/KaspaDollar) · [@asaefstroem](https://x.com/asaefstroem)
- Our 24 Dec 2026 reading of their oracle and roadmap language: [sixpack.wtf/rails-why](https://sixpack.wtf/rails-why.html)
- [Disclaimer](../../DISCLAIMER.md)
