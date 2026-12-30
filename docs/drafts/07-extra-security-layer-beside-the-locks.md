# Draft 07: An extra security layer, beside the locks already there

> **Experimental. We are just trying this.** This is a draft, a random idea that popped up in stp's mind, logged openly so we can study it, even if it is delusional or unrealistic. It is a starting point. It is not finished research, not a peer-reviewed paper, not financial advice, and not a claim about what Kaspa core or any third party will ship. tKAS has no value. Testnet work stays on testnet.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.
>
> **Certainty on this page: C** — opinion, draft idea, or open question — unless a sentence names a public source. [Disclaimer](../../DISCLAIMER.md) · [Index](README.md)

Logged 29 Dec 2026 from a voice note. The long reading, the self-audit, and any later Testnet 14 log live in [STP-KAS/extra-layer](https://github.com/STP-KAS/extra-layer). This page does not pretend that work is finished.

## As it was said

AI is making more cybersecurity trouble, worldwide, in every industry that holds business data. The people who secure that data are in a fight. Rephrased: it is AI against AI, the ones used to defend and the ones used to break in, and the fight is wide. It is not one sector.

The question is whether Kaspa can be an extra layer on top of the rails it already has, including the post-quantum work called PQAI, tried on Testnet 14. Kaspa should not be the only layer. It should not replace the layers a business already uses against cyber threats. It is an extra layer. The study has to say which rails are actually suited to that job, look outside our own notes, and then test on Testnet 14 with the standing rules.

The website we already run, and the desk that sits behind it, are the concrete case. The records we care about are on the local machine. The hard question is what still holds if someone breaks in on that computer.

## What this note refuses up front

A chain does not un-break a computer. If the key that can spend is on the disk the thief can read, the coin that key can spend is the thief's coin as soon as they use it. Post-quantum signatures do not change that. They change a later risk: a future machine forging today's Schnorr signature without ever seeing the key. A thief in the room does not need that future.

"We will not get hacked" is not a finding. This note does not say it.

The long text keeps the same line. [NIST CSF 2.0](https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20) (26 February 2024) already names the work as Govern, Identify, Protect, Detect, Respond, and Recover, done together. Kaspa is not those six. A seal or a covenant can sit inside Protect and Detect, and it can leave a public mark that Respond and Recover can point at. It does not govern a company, inventory its assets, encrypt its files, or staff a night shift.

This is not [Draft 02](02-tor-2-extra-internet-layer-on-kaspa.md). That note is an extra path for internet bytes. This note is an extra lock beside locks that already exist. Mixing the two nicknames would make both of them false.

## What a later test is allowed to claim

Testnet 14 only. Worthless tKAS. The node we already run reported `2.3.0-tn14.1` on 27 December, and the spends that day were Schnorr. Ori Newman's roadmap, 13 December 2026, targets a PQAI hard fork for the end of January 2027, subject to adoption, and says hash-based signatures and QuHash in place of MuHash ([the post](https://someone235.medium.com/kaspas-roadmap-to-the-pqai-era-f8a2560c194e)). Pull request 1199, `OpSphincsPlus`, was merged into the `pq` branch the same day. This draft has not checked whether the desk binary contains that opcode. A Schnorr transaction is not a PQAI result.

A measurement that would actually match this note:

- Seal the hash of a public page. A second person fetches the payload inside the pruning window and checks the hash. The page stays off the chain.
- Spend a coin that needs two keys. A signature from the key that lives on one machine is rejected. Both keys together are accepted.
- Write the fee, the mass, and the confirmation times the standing rules already ask for. One desktop node is labeled as one desktop node.

A first drill was run the same day, on one desktop node, still Schnorr, server `2.3.0-tn14.1`. One signature was rejected. Two signatures were accepted and the seal came back intact. The numbers, and the two earlier rejects that were only a bad stand-in signature, are in [the drill log](https://github.com/STP-KAS/extra-layer/blob/main/docs/tn14-2026-12-29.md). One sample is not a scale test, and a second key on the same machine is not a break-in defense. This page is still the boundary.

## What could break / honest pushback

- "Extra layer of security" will be read as "Kaspa secures the company." The sentence we mean is smaller. Anyone summarizing this note should keep the refusal: it does not replace the current layers.
- PQAI will be pasted onto a Schnorr receipt. The roadmap is a public post. Our last measured signatures were not hash-based. Those are different facts.
- A time-lock without a second key and a watcher only freezes the coin. It does not remove the threat. A 26 December escrow still shows that a key inside the script can leave coins locked. That is not the feature we want for a break-in.
- Sealing customer data, a prompt, or a database publishes it. The file stays local. The chain gets 81 bytes.
- vProgs are not this design. Kaspa Dollar is not a control.
- The fight CISA described in December 2026, agentic tools used to speed intrusions, is not answered by a block explorer. Their public advice is still exposure, patching, logs copied off the machine, and a person in the loop ([the alert, revised 15 December 2026](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks)). We do not repeat their detection rules here.

## Sources

- NIST CSF 2.0, 26 February 2024: [publication](https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20)
- NIST FIPS 203, 204, and 205, approved 13 August 2024: key establishment, and two signature schemes. They are not Kaspa.
- Ori Newman, [Kaspa's Roadmap to the PQAI era](https://someone235.medium.com/kaspas-roadmap-to-the-pqai-era-f8a2560c194e), 13 December 2026
- [rusty-kaspa pull 1199](https://github.com/kaspanet/rusty-kaspa/pull/1199), merged into `pq`
- CISA, agentic-AI adoption guide, [1 May 2026](https://www.cisa.gov/news-events/news/cisa-us-and-international-partners-release-guide-secure-adoption-agentic-ai), and the [15 December 2026](https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks) alert
- The long study: [STP-KAS/extra-layer](https://github.com/STP-KAS/extra-layer)
- [Disclaimer](../../DISCLAIMER.md)
