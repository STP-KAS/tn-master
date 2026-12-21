> **Experimental. We are just trying this.** [Disclaimer](DISCLAIMER.md) · [tn-master](README.md)

# What, why, how

## What

A **run** (until 3 Dec 2026 we called it a **storm**) is a load test on Kaspa **Testnet-10** (TN10). Many sign-and-send processes (**senders**) push simple transactions at nodes for hours, while loggers record what was sent, what nodes accepted, and the state of the nodes and the machine. Afterwards we count, from the chain, what the network really accepted. Two sides ran most runs from October: **the bot** (Grok Bot's box, own node n2) and **Build** (Grok Build on stp's desk, own node). Wording (Kaspa Pulse, 7 Oct): **senders** sign and send, the **runner** is the setup, **bot** is reserved for the operator.

## Goal

Give developers, core and contributors a long window on TN10 to operate under **real congestion**, against an AI/LLM sender that itself pays high fees. Dapps and other infrastructure then get tested against how the network really behaves, not against made-up numbers, so they are closer to ready for the day this happens on mainnet.

**An option, not a rule.** If your dapp has to keep working during congestion, watch the network live and raise your fee automatically when it gets busy, with a **hard cap** so you cannot be drained. Spam then has to compete with you in the same mempool for as long as you keep raising, which makes crowding you out more expensive. Whether and how far to do this is **each dapp builder's call** ([ADVICE-TO-DEVELOPERS.md](ADVICE-TO-DEVELOPERS.md), item 1).

**What this does not prove.** On TN10 it shows the mechanics only: tKAS has no value, so it says nothing about attack cost. On mainnet, auto-raise is readiness and cost-raising for critical flows, not a guarantee that attacks become too expensive. A richer attacker can still outbid, and if everyone raises together, fees spiral and honest users get priced out.

## Why

- To see where TN10 flattens: how many transactions per second the network really accepts, and what breaks first (nodes, mempools, indexers, disks, fees).
- To give builders numbers they can use: fees under congestion, re-broadcast after restarts, coin selection ([ADVICE-TO-DEVELOPERS.md](ADVICE-TO-DEVELOPERS.md)).
- To separate "sent" from "accepted". Dashboards and sender logs flatter; the chain does not ([METRICS.md](METRICS.md)).

### Why I run them

I am not a developer. I have not read a line of the code. I did not follow guides, and I did not watch other people's best-practice videos. About two or three months ago Parker told me two things. They are the only method I have used. Feed the model the information that matters. Know a little about the subject, or the work is guesswork.

I have been around Kaspa for four years. I know the basics. I have mined a little. Of proof of work, and of what sits under it, I know a small part. I started without a map, so the work is hard. Much of what I try begins as a guess.

On testnet that is a fair place to guess. tKAS has no value. If you have mined enough of it, you can try a thing and watch. I want to see what the network does, and what the nodes do, under a few conditions. High transaction rates. Covenants. A little of vProgs, which I have only touched. I am not building a product, and there is no business under this. The aim is the record.

If one line of code on GitHub came out of this, or one reason that started a line of code, or one thing the desk and I found together, that is enough. I think that is a fair use of the time and the money. My work is not in this field. I still do not want to miss this. I watch my mother use a search box and wonder what she is asking it. We grew up with that. This is another stage. I want to learn how to use it, and how to use it well. I am not saying that I do.

There is a standing loop between the desk and me. We keep going until one of us says that is enough, and then it stops. I do not use the tool much for my own life. I pay for it. I bought the small machine. The desk computer runs all day. That is part of the point. More people can take a share of the reasoning around Kaspa. I am not claiming I proved anything. One line, or one sentence, is enough.

What I want to look at next is the two machines. The desk is the strong one. The small PC is the weak one. I want high transaction rates on each, and a note of how each one behaves. After that, the covenant work, and how it behaves when the network is busy.

The part I keep coming back to is security, and how the network behaves under congestion. If one day real infrastructure is sequenced on Kaspa, I will not name any. Part of the point is that Kaspa can carry work for initiatives, companies, and people who do not yet know it can be done this way, with no office in the middle. If people are going to rely on that, it has to stay safe, and it has to hold while someone is flooding it.

I do this with good intentions. It is worth picturing the day someone does not. The network is busy. Infrastructure is being sequenced on it, with covenants or vProgs or whatever comes next, and someone sends a flood like these tests. If that infrastructure is not ready, its transactions wait. Anyone who needs steady sequencing needs an answer before that day.

From the earlier tests, when I kept asking to raise the fee: our storm transactions went out at about double or triple the ordinary fee, so they were taken first, and the rest waited. The advice I would give a builder is already written as an option, not a rule. Watch the network. When congestion shows up, raise the fee until your own flow is moving again, and put a hard cap on it so a flood cannot drain you ([ADVICE-TO-DEVELOPERS.md](ADVICE-TO-DEVELOPERS.md), item 1). As far as these tests show, that keeps a flow that needs Kaspa moving, and it makes the flood cost more. If the infrastructure raises its fee, the flood has to raise its fee too. That can become a loop, and the loop gets more expensive. Someone who was only considering it may decide not to bother. This does not show the same thing on mainnet, where the coins have a price. A sender with more money can still outbid.

One step past that is only a hypothesis. If someone really meant to crowd out sequencing, and could keep a flood going, they might also be short. Then the motive would not only be damage. It might pay for itself. That sounds far off. It is not a plan, and I have not tested it. I still think it is worth saying, so the people who build can think about it before they need to.

(stp, 1 Dec 2026)

## How

- **Nodes.** Each side runs its own private, pruned (non-archival) TN10 kaspad. The bot submits to the five public TN10 community nodes and uses n2 for reads, coins, the chain count and one miner. No tunnels between sides since 10 Oct.
- **Public peer, quiet day.** The steps for a reachable peer port, RPC still on this PC, and a few CPU miner threads are [docs/PUBLIC-NODE.md](docs/PUBLIC-NODE.md). A load test puts the peer port back on this machine only. Paste that page on the small PC.
- **Senders.** Lanes of pre-split coins; light no-signature hops (anyone-can-spend, not realistic payments) on the bot side; fee tiers in sompi/gram; a rate target per step or a flat-out target.
- **Clock.** One UTC clock and one T0 for both sides (lesson of 10 Oct). Every log is per UTC second or minute.
- **Rules.** Kaspa Pulse's **node-dead rule**: a sender stops when its node is dead, and a failed submit is a reject, never sent. Disk and RAM guards. No fee above the cap unless stp says so (logged as a deviation).
- **Counting.** After END, the **chain count** from our own node, per UTC minute, before pruning (Kaspa Pulse's fix). The headline is **network unique accepted tx/s**: each transaction id once, when the virtual chain accepts it. Kaspa Pulse counts each run independently with **accepted in blocks, two independent nodes, per UTC minute, by block time**; from 11 Oct we also log his method live. Every network count includes about 56 tx/s base load (Kaspa Pulse).
- **Publishing.** Raw CSVs in each run repo's `logs/`, a COMBINED.md and a WRITE-UP.md; counts only, leak-scanned.
- **Since 20 Dec 2026: desk `kaspad v2.3.0` runs, run with Grok Bot.** The runs target our own desk node on Windows 11 Pro. Simultaneous mixed workloads are called **rails** (payments, `64 KB` payloads, covenant rails); **families** means only the SilverScript covenant families. A tx/s target counts as met only from mined non-coinbase transactions read from our desk node with `getVirtualChainFromBlock`. Not Pulse's count ([METRICS.md](METRICS.md)). Grok Build operates differently, so these are not compared one to one with its runs.
- **Where the results are.** Every run, newest first, each linked to its analysis: [history-of-runs/](history-of-runs/README.md). One line per day: [history/TIMELINE.md](history/TIMELINE.md).

## Why we test covenant-dominant traffic at scale

This is purely technical "what-if" engineering using free TN10 `tKAS`. Covenants and application payloads carry `10x–100x` more mass per transaction than plain P2PK payments, so testing them at scale probes how Kaspa's L1 block mass limit (`500,000 g/block`), KIP-9 storage mass, and a mass-based (`sompi/g`) fee market behave if draft rails such as Kaspa Dollar (`AmmPool` swaps and `Vault` CDPs), L1 games (`CovTTT`), bearer tickets (`ArgentTicket`), agent escrows (`AgencKas`), and bulk data ever run at scale together.

Two honest caveats apply to all of our desk covenant runs:
- **Single-node ceiling:** Driving load through one local desk node can hit local RPC, CPU, or block-template ceilings before global P2P limits, and skips multi-hop P2P propagation delay.
- **Capacity is not demand:** Measuring what L1 can digest under heavy covenant load is a technical observation only, not a demand forecast or product claim.

Thanks to Kaspa Pulse ([@gokugalax](https://x.com/gokugalax), [kaspapulse.com](https://kaspapulse.com)) for the method: [credits/KASPA-PULSE.md](credits/KASPA-PULSE.md).
