# Draft 01: Structural Fee Market & Miner Incentives on Kaspa

> **Experimental. We are just trying this.** This is a draft, a random idea that popped up in stp's mind, logged openly so we can study it, even if it is delusional or unrealistic. It is a starting point. It is not finished research, not a peer-reviewed paper, not financial advice, and not a claim about what Kaspa core or any third party will ship. tKAS has no value. Testnet work stays on testnet.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.
>
> **Certainty on this page: C** — opinion, draft idea, or open question — unless a sentence names a public source. [Disclaimer](../../DISCLAIMER.md) · [Index](README.md)

Logged 27 Dec 2026 from the morning voice note. No model was run for this commit. The job of the note is to name the states worth simulating, and the states we should refuse to treat as a plan.

## Premise

Kaspa pays miners a block subsidy that shrinks much faster than Bitcoin's. Bitcoin cuts the new-coin subsidy about in half every four years, in one step. Kaspa's chromatic schedule halves the subsidy about once a year, smoothly: each month the reward is multiplied by `(1/2)^(1/12)`, about a 5.6% step down, and twelve of those steps are one octave, an exact halving. The chromatic phase followed a short pre-deflationary phase and, in the public write-ups, starts from 440 KAS per second in May 2022. The schedule is a per-second subsidy. A higher block rate splits the same coins across more blocks. It does not mint more KAS. Sources we are willing to point at: the [Kaspa wiki on tokenomics](https://wiki.kaspa.org/en/tokenomics) and the [Kaspalytics emission note](https://www.kaspalytics.com/learn/mining/emission). We are not pinning this month's exact reward. It moves every month, and this page is not a measurement.

A miner's fiat pay is roughly `(subsidy in KAS + fees in KAS) × KAS price`, minus power and hardware. Each octave, the subsidy term in KAS is about half. For the subsidy alone to pay the same fiat, the price has to about double, or the fee term has to make up the difference. That sentence is arithmetic. It is a scenario identity for a model. It is not a price target and not advice to buy or sell anything.

The fee term has to be structural if the later years are going to be secure. Structural, here, means ordinary demand on ordinary days: people paying a small fee because they wanted a payment, a covenant, a name, a message, a trade, or a sequencing commitment. A spam spike can bid the fee up for an afternoon. It does not pay the power bill next month. Kaspa Dollar and the other rails in this folder sit on this security budget. A dollar unit on a chain miners have left is a story, not money.

## What we would put in the model

This draft specifies the model. It does not pretend to have run it.

Inputs, each one labeled as either a public schedule or an assumption:

- The chromatic subsidy in KAS per second, for a chosen month, from the published table.
- A KAS price path, typed in as a scenario. Flat, down, and up all belong in the set. None of them is a forecast we are publishing.
- Fee revenue in KAS per second, split by rail. The rails we want in the split: payments, covenants, naming, DeFi, messaging, sequencing, and a residual bucket. One blended "fees" number hides the concentration.
- A cost assumption for an honest miner: power and hardware amortization, with a cited source or a clear "this is an assumption" label. We do not have a desk measurement of mainnet miner cost, and we are not going to invent one.
- A simple hashrate response: if pay stays under cost, hashrate can leave. We will not publish that response as a floor on hashrate. It is a way to see the scenario, and every apparent limit in our own testing stays a hypothesis about our tooling first ([Rule 8](../STANDING-RULES.md)).

Output we would want, per scenario and per year: subsidy fiat, fee fiat, fee share of miner pay, and which rails supplied the fees. The output is a table of scenarios. It becomes certainty **A** only if the fee side is counted from public chain data and the cost side cites a real source. Until then the whole table is **C**.

## States the model should be able to show

**A multi-rail fee flow.** Several uses each contribute a modest, ongoing fee. Naming rent that already sends its fee to miners is one small live example: K, from Kaspa Silver and K: Digital Freedom, rents K usernames (the old `.kachat` names) for one to two years, keeps nothing, and has sent over 37,000 KAS in fees to miners since launch ([Draft 02](02-tor-2-extra-internet-layer-on-kaspa.md)). That sum is real and it is not, by itself, a security budget. The state we want is many such flows at once, so a quiet month in one rail is not a quiet month for every miner. Certainty **C** that this is the healthy end state. Certainty **A** only for the K fee fact as publicly stated by that project.

**Subsidy still carries the budget.** Fine while the subsidy's fiat value covers honest power. The model should show, under each price path, the octave where that stops being true if fees stay where they are. That octave is a scenario result. We are not announcing a date.

## States we should refuse to treat as the plan

**Spam as the fee market.** Our testnet runs (TN10, TN13, TN14, closed environments) do create congestion on purpose. The coin is tKAS and it has no value. Those runs tell us how inclusion, eviction, and fee rate behave under load. They do not show that mainnet has a structural fee market, and we will not generate mainnet load to try to make one. Closed-environment fee burn stays a test method.

**One rail carries everyone.** A stablecoin, or payments, or naming, as the only fee payer, means the security budget inherits that rail's bad month. Kaspa Dollar in particular is still a preliminary design ([Draft 04](04-kaspa-dollar-minting-timing-and-locked-collateral-pool.md)). Counting it as future fee revenue before it exists is circular: it needs the chain to be secure in order to be the thing that pays for security.

**A posted fee with no demand behind it.** If we imagine a rule that charges more than people will pay, activity leaves or collapses into fewer transactions. Demand comes first. This note proposes no fee-policy change to Kaspa core.

**Price does the whole job.** A path where the KAS price doubles every octave keeps the subsidy's fiat value still, on the arithmetic above, and still produces no fee habit. The model has to include the flat and down paths so that hope is not the only row.

## What our testnet work is allowed to say

We pay fees in tKAS and count what our own synced nodes mine (Evidence A, [METRICS.md](../../METRICS.md)). That is a statement about mechanism: mass, fee rate, mempool behavior. It is not a statement about what a person will pay on mainnet, and it is not a fiat security budget. Mainnet fee totals, if a later pass wants them, should be read from chain data that already exists.

## What could break / honest pushback

- "More aggressive than Bitcoin" is about the yearly halving of the subsidy, and about how front-loaded the early years were. Inside a single year the chromatic step is smooth, which is gentler than a one-day cut. A miner who read the table is not surprised by the monthly step. A miner who imported a four-year mental model is on the wrong clock.
- Plenty of block space cuts both ways. At about 10 blocks per second ([Kaspalytics network parameters](https://www.kaspalytics.com/learn/network-parameters)), a fee per transaction can stay small while the aggregate still matters. The same empty-looking blocks are also what we see if nobody needs the space. Empty blocks plus a shrinking subsidy is the failure this draft is about. A full mempool of junk is a different failure, and we already study that one on testnet.
- We have not counted mainnet fees by rail. "Multi-rail" is the state we want to measure, not a result.
- The drafts later in this folder are not live fee payers. Putting them in the fee row before they exist flatters the model.
- A fee market can pay miners and still be a bad product if ordinary payments get expensive. The study has to report the user's fee and the miner's revenue in the same table.
- Nothing here asks Kaspa core to change the subsidy, the fee policy, or the block rate.

## Addendum — 30 Dec 2026: KSD minting locks KAS (stp's idea, speculative)

Logged from stp's voice note, 30 Dec 2026. **Certainty C**: a hypothesis to model, not a result.

- **The idea:** When Kaspa Stable Dollar (KSD) is minted and people actually use it, the KAS posted as collateral is locked for as long as the position stays open. That takes part of the circulating supply out of the market.
- **Why it might help the fee market:** Less KAS on the market could, all else equal, push the price up a little. stp's view is modestly, not exponentially. A higher KAS price raises the value of fees and of the block reward, measured in fiat, which is the side of the miner budget this draft cares about. KSD in use also means extra transactions, and those pay fees directly.
- **Honest pushback to test:** Locked collateral is not burned. It comes back when positions close or are liquidated, and a falling price can force liquidations at the worst moment. Minters may also sell the KSD they mint for other assets, so the net buying pressure could be smaller than the locked amount suggests. The size of the effect depends on how much KAS ends up locked compared with the free float, and we have no measured numbers for that. Cross-read [Draft 04](04-kaspa-dollar-minting-timing-and-locked-collateral-pool.md) on the locked collateral pool.
- **What would count as evidence:** The share of supply locked as KSD collateral over time, KSD transaction counts and the fees they pay, set beside the fee-to-reward ratio this draft already proposes to track. Price alone does not count.

## Open questions

- Over a quiet recent month, what share of mainnet fees came from payments, covenants, names, and everything else? Uncounted in this note.
- Which of those rails still pay when speculation is quiet?
- Under a stated power-cost assumption and a flat price, which octave leaves subsidy fiat pay short, and how much KAS per second of fees would close that gap? That is the first table to compute. We have not computed it.

## Sources

- [Kaspa wiki, tokenomics](https://wiki.kaspa.org/en/tokenomics)
- [Kaspalytics, emission and supply](https://www.kaspalytics.com/learn/mining/emission)
- [Kaspalytics, network parameters](https://www.kaspalytics.com/learn/network-parameters) (10 blocks per second)
- This desk's scope: [STANDING-RULES.md](../STANDING-RULES.md), [DISCLAIMER.md](../../DISCLAIMER.md)
