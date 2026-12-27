# Drafts 02 and 05 — records, names, and the app split

> **Experimental. We are just trying this.**
>
> A number here is a scenario or a testnet measurement, labeled as which. It is not a price, not a fee to copy, and not a claim about Kaspa core or about Project Staghunt or Kaspa Dollar shipping anything. tKAS has no value.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning.
>
> [Disclaimer](../../../DISCLAIMER.md)


## What partly sequenced means here

On chain: a 38-byte payload. Magic, version, kind, and a 32-byte hash. Off chain: the document. Kinds: 1=commitment, 2=name_anchor, 3=hunt, 4=payment_intent.

The payload does not contain the document. A second person hashes the document and compares. Tests check that the document bytes are not a substring of the payload.

Pruning: the payload sits in the block. After the node prunes that block, this hash is not in the UTXO set. The prototype verifies while the node still returns the block. It does not make the record survive pruning. That open question stays open.

## Three name systems

We did not buy a name and we did not query their contracts. The table is the draft's reading of their public pages.

| System | Term | Fee destination, as they tell it | Covenant, as they tell it | Our check |
| --- | --- | --- | --- | --- |
| KNS `.kas` | Their migration is in motion | Not shown to us | Moving onto covenants on testnet | Not run |
| K username | Rent, one to two years | They say miners receive all of it, and over 37,000 KAS so far | Covenant gifting in their 5.5 notes | Not audited |
| dotk `.k` | Until the holder releases it. No rent in that design | Not shown to us | They describe a mainnet covenant, live 13 Sep 2026 | Not bought |

A classroom name anchor in `offchain/name-anchor.json` is none of these three. The TN14 transaction hashes that file. It does not register a `.kas`, a K username, or a `.k` name.

## Super-app

First job that must work with no chain: **message**. First chain job: **confirmed_payment**. The feature list is the analogy. The control structure we are refusing is a vendor or a model that can spend.

The local agent can draft, summarize, explain a fee, and prepare a payment. It has no spend key. `confirm_and_send` refuses unless the person passes confirmation. The chain port refuses a document that contains a message body.

| Channel | What the person can do | What we give up | Strict build |
| --- | --- | --- | --- |
| ubuntu | Install from a source they choose | The largest audience | yes |
| windows | Sideload, with SmartScreen in the way | A quiet first launch, unless the binary is signed | no |
| macos | Sideload if they override Gatekeeper; smooth if notarized | Either friction, or the vendor scan | no |
| android | Sideload, with Play Protect in the way | The easy store install | no |
| ios | Store review, or a narrow legal alternative | The full feature set | no |

Ubuntu is the strict build on paper. This session ran the library on the desktop's Windows host. That is the second channel, not a store submission. No notarization check was performed. No phone build.

AI chores implemented: draft a reply, summarize a thread, explain a fee, prepare a payment. Failure mode for each: the draft can be wrong, and the payment cannot leave without the person. A model that holds a seed is out.
