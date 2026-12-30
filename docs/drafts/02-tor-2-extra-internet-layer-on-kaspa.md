# Draft 02: "Tor 2.0" — Extra Decentralized Layer of the Internet Partly Sequenced on Kaspa

> **Experimental. We are just trying this.** This is a draft, a random idea that popped up in stp's mind, logged openly so we can study it, even if it is delusional or unrealistic. It is a starting point. It is not finished research, not a peer-reviewed paper, not financial advice, and not a claim about what Kaspa core or any third party will ship. tKAS has no value. Testnet work stays on testnet.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.
>
> **Certainty on this page: C** — opinion, draft idea, or open question — unless a sentence names a public source. [Disclaimer](../../DISCLAIMER.md) · [Index](README.md)

Logged 27 Dec 2026 from the morning voice note. There is no client, no relay design, and no network trial in this commit.

## Premise

Tor gives strong privacy, and multi-hop onion routing makes it slow. The idea on the table is an extra decentralized layer of the internet, partly sequenced on Kaspa, that would aim at a similar job with less delay. The name "Tor 2.0" is stp's nickname for the sketch. It is a nickname. This note does not claim Tor's threat model, Tor's anonymity, or a replacement for Tor.

The split is the whole design constraint. Kaspa is the place for sequencing (the order of commitments), for identity and naming anchors, for payments, and for commitments such as a hash of something that lives elsewhere. Bulk traffic stays off the chain: the packets, the files, the streams, the conversation itself. A chain that is good at ordering short facts is a bad place to carry a video or a chat log. Our own sequencing study already sorts the same way: compact commitments fit the native lane; bulk payloads are a poor fit ([sequencing study, 21 Dec 2026](../2026-12-21-kaspa-sequencing-study.md)). That study is testnet evidence about shape. It is not a deployment of this layer.

## What "partly sequenced" has to mean

On the chain, a short record: who paid, which name was bound, which commitment was published, and in which order. Off the chain, the path the bytes actually take, between machines the users run. If a later design cannot say, in one sentence, which of those two buckets a given byte is in, the design is not ready.

Payments on this layer are also the fee story in [Draft 01](01-structural-fee-market-and-miner-incentives.md). Every commitment and every name renewal that people actually use is a small, repeatable miner fee. That is interesting only if people use it on ordinary days.

## Decentralized names

The role people know from ENS on Ethereum is a name that points at a key or a service, registered in public, without a single company's DNS as the only copy. Kaspa already has three efforts that aim at that role. They are not one system, and they do not share one set of rules. Any extra layer that needs "a Kaspa name" has to pick, or has to resolve across them, on purpose.

**KNS (`.kas`).** A decentralized Kaspa name service. Public docs: [KNS overview](https://kns-2.gitbook.io/kns-docs-1/overview) and [Kasanova's "what is KNS"](https://docs.kasanova.app/domains/what-is-kns). The project has also been moving `.kas` names onto Kaspa covenants on testnet. We have not run that migration, and we do not speak for it.

**K: Digital Freedom Powered By Kaspa** ([kdigitalfreedom.app](https://kdigitalfreedom.app), [@Kdigitalfreedom](https://x.com/Kdigitalfreedom)). Kaspa Silver ([@KaspaSilver](https://x.com/KaspaSilver)) is a builder and contributor. K launched `.kachat` domains, now usernames in K. A name is rented for one to two years. It is not owned forever. The project states that 100% of the fees go directly to Kaspa miners and that K collects nothing, and that miners have received over 37,000 KAS in fees since launch. K 5.5 added covenant-based gifting and invite links. Those are their public claims. We have not audited the fee flow for this note.

**dotk (`.k`).** [dotk.name](https://dotk.name), [@dotk_name](https://x.com/dotk_name), built by supertypo ([@supertypo_kas](https://x.com/supertypo_kas)), who also made [kaspa.stream](https://kaspa.stream). It went live on Kaspa mainnet as a native system on 13 Sep 2026: trustless, covenant-enforced `.k` names on L1. Names last until the holder releases them. There is no recurring rent and no expiry in that design. Subnames are part of it (their example shape is `dev.project.k`). Again, their public description. We have not bought a name and we do not speak for supertypo.

A study that treats "Kaspa names" as one dropdown is already confused. Rent versus permanent, and "fees to miners" versus "we have not been told where the fee goes", are different products. Draft 01 can count K's miner fees because K stated that destination. It cannot count KNS or dotk fees as miner revenue until someone shows the destination.

## Operating systems

The first clients this sketch cares about are Linux, Windows, and macOS, in that family: desktop and laptop systems a person can install software on without a phone-store review. Mobile is a real later argument. It is written in [Draft 05](05-wechat-super-app-cross-os-censorship-resistance-and-ai.md), because the store rules are the whole of that argument. Chasing a phone build first would let the strictest store decide what the layer is allowed to be. That choice will slow adoption. We would rather say so here than discover it after a year of interface work.

## What a later study would actually do

All of this, if it ever leaves the page, starts on testnet with worthless tKAS:

- Publish a commitment, a name anchor, and a payment, and confirm they are short records.
- Keep the payload off the chain by construction, and check that the chain record still lets a second person verify the commitment.
- Resolve one name from each of the three systems and write down, in a table, rent, expiry, fee destination, and whether a covenant holds the name.
- Do that from a Linux build, a Windows build, and a macOS build. Phone builds stay out of the first pass.

No mainnet stress, no mainnet load, no mining plan. Reading public name registrations that already exist is fine. Generating traffic to "see what happens" on mainnet is out of scope.

## What could break / honest pushback

- The nickname overclaims. A hash on Kaspa does not hide a packet. Tor's privacy comes from the onion path and the relay set. This sketch has not proposed either. Calling the sketch Tor 2.0 is allowed as stp's label. Shipping that label on a binary would be false advertising.
- Public names and hidden services want opposite things. A `.kas`, a K username, or a `.k` name is public. That is useful for a service that wants to be found. It is the wrong tool for a service that wants to be invisible. The study has to say which audience it serves.
- Three naming systems can fork the layer into three audiences who cannot find each other. "Support all three" is easy to write and expensive to keep true, especially while KNS is still moving covenants on testnet and the other two are described as mainnet systems.
- "Partly sequenced" slides, under excitement, into "put the chat on chain". Our bulk-payload testnet work is why the line stays in writing. Short commitments. Bytes elsewhere.
- Sequencing gives order and a timestamp inside a pruning window. It does not, by itself, give a private path, a reputation system, or a defense against someone who watches the off-chain relays. Those are separate problems this note does not solve.
- Desktop-first is a deliberate narrowing. Most people live on a phone. [Draft 05](05-wechat-super-app-cross-os-censorship-resistance-and-ai.md) owns that tension. This note does not resolve it by pretending phones are easy.
- We are not building the layer in this commit, and Kaspa core has not been asked to.

## Open questions

- Which name system, if only one can be first, has the rules a desktop client can explain in a paragraph?
- What is the smallest on-chain record that lets a second person check "this off-chain blob is the one we meant", and how does that record survive pruning?
- How slow is "slow" for the off-chain path we would actually accept, and what privacy does that path honestly provide? Unanswered until there is a design, and this note is not that design.

## Addendum — 28 Dec 2026: "K-Tor project" access paths & home node/miner question

Logged 28 Dec 2026 as additional scope to study in the coming weeks (with Grok Build, Grok Bot, and our own compute). **Not studied yet in this commit** — recorded openly so we can examine it critically and push back where needed. Working label: **K-Tor project** ([sixpack.wtf drafts](https://sixpack.wtf/drafts.html)).

### Access paths to study

1. **Simple software path (browser or app across OSes):**
   - Study whether a lightweight browser-style client (comparable in user flow to Tor Browser) or standalone app is viable across **Windows, macOS, Linux, iOS, Android, and other desktop/mobile operating systems**.
   - Explicitly assess OS-level and store-level censorship risks (code-signing, notarization, app-store takedowns, enterprise/OS blocks on Windows, macOS, iOS, and Android).

2. **All-in-one secure stack / dedicated hardware link (node + modest home miner):**
   - Study whether a hardened, self-contained OS/software stack — or a dedicated small hardware device linking desktops and laptops directly to the K-Tor layer — could serve simultaneously as:
     - direct, censorship-resistant access to the extra internet layer sequenced on Kaspa,
     - a Kaspa node, and
     - a **modest home miner** (intentionally small hash power, not heavy industrial mining).
   - **Hypothesis to test:** alongside **Kaspa Stable Dollar (KSD)** (treated here as an active study/simulation track rather than a mere draft), running a small home miner could broaden global network connectivity and security while giving everyday users a trickle of KAS (even a few KAS or less per week, depending on price) — enough to fund light online actions like chatting and to hold hard money directly. Heavy network usage would still come from larger miners or users buying KAS / KSD.

3. **Alternative access architectures & honest pushback:**
   - Evaluate plainly whether either or both paths above are realistic or impractical ("delusional"), and map out **other** candidate architectures for the most secure, censorship-resistant direct access to an extra internet layer sequenced on Kaspa.

## Sources

- KNS: [overview](https://kns-2.gitbook.io/kns-docs-1/overview), [Kasanova](https://docs.kasanova.app/domains/what-is-kns)
- K: [kdigitalfreedom.app](https://kdigitalfreedom.app), [@Kdigitalfreedom](https://x.com/Kdigitalfreedom), [@KaspaSilver](https://x.com/KaspaSilver)
- dotk: [dotk.name](https://dotk.name), [@dotk_name](https://x.com/dotk_name), [@supertypo_kas](https://x.com/supertypo_kas), [kaspa.stream](https://kaspa.stream)
- Shape of what fits on L1, from our testnet work: [sequencing study](../2026-12-21-kaspa-sequencing-study.md)
- K-Tor project draft index: [sixpack.wtf/drafts.html](https://sixpack.wtf/drafts.html)
- [Disclaimer](../../DISCLAIMER.md)
