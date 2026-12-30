# Draft 06: Project Staghunt (Yonatan Sompolinsky, staghunt.ai) + Oxford Union Talk/Q&A + Price-Psychology Reality Check

> **Experimental. We are just trying this.** This is a draft, a random idea that popped up in stp's mind, logged openly so we can study it, even if it is delusional or unrealistic. It is a starting point. It is not finished research, not a peer-reviewed paper, not financial advice, and not a claim about what Kaspa core or any third party will ship. tKAS has no value. Testnet work stays on testnet.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.
>
> **Certainty on this page: C** — opinion, draft idea, or open question — unless a sentence names a public source. His papers and talks are his. Our reading of how they sit on Kaspa is ours. [Disclaimer](../../DISCLAIMER.md) · [Index](README.md)

Logged 27 Dec 2026 from the morning voice note. We read his April 2026 six-pager and his March 2026 Oxford Union address, and we stuck to those pages plus the primary links below. Community speculation about what Staghunt "really" is stays out. We have not re-watched the Oxford Q&A for this pass. The link is here so the next pass can.

## Primary sources

- Project: [staghunt.ai](https://staghunt.ai)
- Six-pager (April 2026): [hashd.ag/project-staghunt-six-pager.pdf](https://hashd.ag/project-staghunt-six-pager.pdf)
- Oxford Union address (March 2026): [hashd.ag/oxford-union-address.pdf](https://hashd.ag/oxford-union-address.pdf)
- Oxford Union address, video: [youtube.com/watch?v=VIZGKoIaGR0](https://www.youtube.com/watch?v=VIZGKoIaGR0)
- Oxford Union Q&A, video: [youtube.com/watch?v=S1dS1xvvFss](https://www.youtube.com/watch?v=S1dS1xvvFss)
- CoinDesk sponsored profile (30 Jun 2026): [Beyond self-custody](https://www.coindesk.com/sponsored-content/beyond-self-custody-staghunt-and-the-missing-layer-of-the-internet). Sponsored copy is a pointer. The six-pager and the Oxford address are the specification we are willing to summarize.
- Ongoing academic work, as of October 2026, on conditional-action execution, with David Parkes (Harvard), Xintong Wang (Rutgers), and Ori Newman. We do not have a paper title in hand for this note, so we do not invent one.

Yonatan Sompolinsky ([@hashdag](https://x.com/hashdag)) is the author of those pages. Project Staghunt is his project. It is not this desk, and it is not a Kaspa core release.

## Azazel and Moloch

His framing, same in both texts we read. The Prisoner's Dilemma is Moloch: both players would gain from cooperating, each has a reason to defect, and both defect. A lot of political reflex treats every social failure as that game, and then asks for a central institution to restrain selfish people.

He says the game people are often actually playing is Rousseau's stag hunt. Two hunters eat well if they take a stag together. Each can eat poorly, and safely, by taking a hare alone. If they are stuck hunting hares, the failure is not "someone cheated the team". Cooperation, once reached, is stable, because neither hunter wants to defect from the stag. The failure is reaching the stag at all. The hunter who shows up alone goes hungry.

He names that second demon Azazel: "the deity of the wilderness, pre civilization, where humans wander alone and no associations form." If the problem is Azazel, people do not need their selfishness corrected. He writes that they already want to collaborate. What is missing is a way to communicate a commitment and bind the shared action. In the Oxford address he puts the same point on the internet itself. He calls the internet the democracy in the worst shape: broad speech, constant participation, and almost no capacity to act on agreement. Free interaction still leans on outside institutions to enforce the transaction. The six-pager's last section says the internet connected strangers and still issued no "write" permission on shared state for a group that formed on Tuesday and may be gone on Friday.

Cheap talk does not close that gap. Moving alone is the risk: the only liquidity provider in an empty pool, the only person who left the old app, the only one who showed up for the stag. An assurance contract, in his citation of Bagnoli and Lipman (1989), is the shape of the fix: "I will do X if N others do X." In his stack that conditional commitment is an intendo.

## Stag, intendo, pack, hunt

From the six-pager's glossary and from the Oxford walk-through:

- **Stag.** A coordination market. It names the better outcome, the execution logic, and who is eligible.
- **Intendo.** A signed conditional commitment to join. Each person sets their own threshold. A tenured professor and an assistant professor, in his example, do not need the same number of colleagues.
- **Pack.** The accumulation. Intendos cluster. People can still walk away. The aggregate stays opaque.
- **Hunt.** A subset is found whose thresholds are all satisfied inside the subset. That subset executes atomically. Intendos left over can wait for a later hunt.

He wants these to compose. His Oxford example is investors who commit "I invest if this hunt completes", so users, capital, and infrastructure show up in one atomic step. Nobody in particular is appointed to engineer the society. His word for the thing he does not want running it is a Leviathan, or a superintelligent singleton.

The six-pager adds a market temper to this. The rails should be unopinionated about the cause. They should allow different risk thresholds. They should be able to condition on outside facts and on other intendos. And they should shield the intendo, because being the first to say "I would leave" is itself a risk: politics, front-running, a small effort that can be snuffed out while it is visible.

One mechanism he spends real time on is DAC. In the six-pager, a DAC-backed hunt pays the participant if the hunt fails, the reward is funded by the entrepreneur who spotted the stag, and that payment is what makes joining a dominant strategy. Hence the name, in his text. The lifecycle he writes down is: entrepreneur spots a stag, seeds a DAC-backed hunt, intendos accumulate and are paid if it fails, signals move peer to peer, the pack stays opaque, compute looks for a subset that can all say yes, the threshold hits, the hunt executes atomically.

## The four axioms

He calls these axiomatic for the core primitive. The wording below follows the six-pager, section 3, shortened only by compression.

**1. Coordinated atomicity.** The qualifying subset executes together. No partial execution and no gradual commit. A partial commit would destroy the assurance that you will not be the only one who moved.

**2. Accumulation opacity.** Nobody, including the operators, can see how close the initiative is to firing. It crosses or it does not. The implementation he points at is not a slogan. Standard interactive secure multi-party computation is, in his words, the wrong shape for continuous evaluation over an open set, because of round complexity. The mostly non-interactive alternative he names is threshold fully homomorphic encryption: a shared public key up front, and a light multi-party step only when decrypting a subset that already qualifies. He also writes the cost plainly. The overhead is on the order of five or six orders of magnitude at a 128-bit security parameter. His feasibility path is mixed mode: typically less than 5% of the program, the sensitive "leaf state", runs encrypted, and the rest runs in the clear. That "typically" is his engineering judgment in the six-pager. We have not benchmarked it.

Opacity fights discovery. If peers cannot see the pack, the pack does not spread. His patch is designated verifiable proofs (and multi-party designated verifier signatures): a person can convince a peer, or a small set of peers, and the proof is deniable if it leaks. He points at [eprint.iacr.org/2019/1153](https://eprint.iacr.org/2019/1153). In his lifecycle, DVPs are how a signal moves through a group chat while axiom 2 still holds. They are the discovery tool. Threshold FHE is the hiding tool. They answer different sentences, and both have to work.

**3. Capital multiplexing.** The same capital can back several markets at once. Whichever commitment fires first is the one that spends it. His example is one sum backing both a liquidity bootstrap and a supply lock, and, separately, intendos that even conflict: two exits, whichever threshold hits first. He argues this is native to crypto rails because a bank API will not let you pre-authorize a conditional pull without handing the service the money up front.

**4. Composability.** The output of one market is a valid input to another, and can sit next to other shared-state contracts. Coordination markets as building blocks.

The algorithm under the pack, which is what makes a composed stack computable, is in his stack section. "What is the largest subset whose thresholds are all satisfied inside the subset?" For monotone intendos (thresholds on headcount or on capital) he places the problem in monotone fixed-point computation, with incremental algorithms he describes as polylogarithmic or constant time, amortized. The state is still polynomial in the worst case inside that monotone family. Non-monotone intendos, such as "only if the pack stays under a size", he calls NP-hard in general, and he says they should stay outside the rails. DAC's fail-reward is the incentive layer on top of this, funded by the entrepreneur, and it can also be what pays the compute. It is not a fifth copy of the composability axiom. Composability is the Lego rule. The fixed-point solver is how a pack is resolved. DAC is why a selfish person shows up before the stag is certain.

## Real-time decentralization, and Kaspa's block rate

He asks for a property he says the usual list skips: not only censorship resistance, permissionlessness, and neutrality, but how fast those properties hold. A system that will eventually include a transaction, an hour later or a minute and a half later, is still fragile for a large financial move, because the move is a cascade. Coordination is that kind of move.

The dangerous gap, in his words, sits between axiom 1 and axiom 2. The threshold has been crossed, and the hunt has not been sequenced yet. Anyone who can see or influence that gap has a manipulation window. He wants the gap minimized. He names the metaproperty real-time decentralization, RTD. He also says the longer architecture note comes later. In the six-pager, Kaspa appears as one venue in a liquidity-migration example (leave a pool where liquidity is stuck, thresholds such as the ones he lists, capital stays productive until the subset fires). He does not, in the pages we read, declare that Project Staghunt is deployed on Kaspa.

Our reading, certainty **C**, and labeled as ours: Kaspa's live proof of work runs at about 10 blocks per second ([Kaspalytics network parameters](https://www.kaspalytics.com/learn/network-parameters)). If a hunt's execution is actually a Kaspa transaction, the wait to be ordered is on the order of the block time, not on the order of a ten-minute block or a committee round measured in minutes. That is what "minimize the manipulation window" looks like when you plug his requirement into this chain's public block rate. It is a reason a sequencing layer for Staghunt-shaped events would care about Kaspa. It becomes a claim that Staghunt runs on Kaspa only when his architecture note says so and the software exists. The October 2026 academic work with Parkes, Wang, and Newman is the right kind of next primary source, because it is about conditional-action execution, which is the intendo. We will read it when we have the paper. We will not paraphrase a paper we have not opened.

## How this meets the extra internet layer

[Draft 02](02-tor-2-extra-internet-layer-on-kaspa.md) is a pipe, a name, a payment, and a commitment. [Draft 05](05-wechat-super-app-cross-os-censorship-resistance-and-ai.md) is an app on that pipe. Neither one, by itself, gives a crowd a way to move together. His Oxford point is that speech without a binding action leaves the internet unable to act on agreement. A `.kas` name, a K username, or a `.k` name can say where a service is. A coordination market is how a thousand people commit to show up there on the same day, each with their own threshold, without being the only one who moved.

That is the connection we are willing to write. Staghunt does not replace the off-chain path, and the extra layer does not implement his four axioms. They meet at the moment of switching: new app, new pool, new name, new payee. The chain's job in that moment, if his RTD argument holds, is to sequence the atomic step quickly and in public. Certainty **C**.

## stp's price-psychology reality check

Separate from Sompolinsky's papers. This is stp, on the morning of 27 Dec 2026, certainty **C**. We are logging it in his spirit, on purpose, including where it is uncomfortable:

None of this works without real traction on Kaspa. Today, most KAS holders are underwater, at a loss. Expecting them to spend KAS, or to convert into Kaspa Dollar, forces them to realize that loss, unless they buy fresh KAS specifically to spend at will. Realistic broad adoption likely needs price recovery, ideally around the all-time high, as a practical inflection point.

He means the whole stack in this folder. A fee market ([Draft 01](01-structural-fee-market-and-miner-incentives.md)) needs someone paying fees. An extra layer and a super-app need someone spending. Kaspa Dollar needs someone willing to lock KAS ([Draft 03](03-mined-kas-to-kaspa-dollar-and-hardware-decentralization.md), [Draft 04](04-kaspa-dollar-minting-timing-and-locked-collateral-pool.md)). A coordination market needs capital that will actually move. A holder sitting below their cost basis does not volunteer for that. Fresh coins, bought or mined for the purpose, are the exception he allows.

We have not measured holder cost basis. "Most holders are underwater" is his read of the market, not a chain statistic. There is no all-time-high price printed here, on purpose. This is not a prediction and not a request that anyone buy KAS.

## What could break / honest pushback

- His theory can be right and still be years from a system. The six-pager says a longer architecture note will follow. Opacity at five or six orders of magnitude of overhead is his own warning. Mixed-mode "under 5%" is a hope about program shape until someone measures a real intendo circuit.
- DAC fail-rewards need a solvent entrepreneur. If the fail-reward is unfunded, joining is not a dominant strategy and the mechanism has reverted to an ordinary assurance contract, which he says historically collapsed into a niche or a coupon site.
- Non-monotone intendos are the ones product people will ask for ("cap the crowd"). He already put them outside the rails as NP-hard. A demo that quietly adds them is not his design.
- DVPs, threshold FHE, and the fixed-point solver are research components. Writing them in one pipeline diagram does not make a testnet deployment. We should not announce one.
- Applying RTD to Kaspa's 10 blocks per second is our step. If the hunt cannot be expressed as something Kaspa can sequence, the block rate is irrelevant to the gap. Compact commitments fit what we have measured. A giant private computation does not go on L1. The same split as Draft 02 applies: sequence the atomic fact, keep the bulk elsewhere.
- The price-psychology point can be wrong in several boring ways. Some holders are not underwater. A new buyer has no old loss to realize. A name rental paid in freshly bought KAS can grow while the old bag sulks. K's username fees, already paid to miners ([Draft 02](02-tor-2-extra-internet-layer-on-kaspa.md)), are a small existence proof that someone spends. "We need the all-time high" can also become a reason to wait forever, and [Draft 04](04-kaspa-dollar-minting-timing-and-locked-collateral-pool.md) points out that minting into that high manufactures the liquidation cohort. Both notes stay. They do not cancel each other.
- The CoinDesk piece is sponsored. If it disagrees with the six-pager, the six-pager wins.
- Silly community readings of Staghunt are out of scope even when they are entertaining. If it is not in his paper, his talk, the Q&A, the profile, or the academic byline above, this desk does not need it.

## Open questions

- When the October 2026 conditional-action paper is public, does its execution model match the intendo in the six-pager, and where does Ori Newman's part touch Kaspa specifically? Unread here.
- Which axiom fails first if someone tries to sequence only the hunt's outcome on Kaspa and keep the pack's ciphertext off chain? A design question, not a result.
- What evidence, other than price, would show "traction" in the sense stp means: fees by rail, names renewed, KSD minted from fresh KAS? [Draft 01](01-structural-fee-market-and-miner-incentives.md) is the fee half of that scoreboard, and it is still uncounted.

## Update — 28 Dec 2026

![staghunt.ai/signin on 28 Dec 2026](assets/2026-12-28-staghunt-signin.png)

- A sign-in route is now reachable from the landing page at [staghunt.ai/signin](https://staghunt.ai/signin) (HTTP `200`, Caddy-served SPA bundle with `last-modified: 28 Dec 2026 15:16` Brussels / `14:16:16 GMT`, HTML title `"Staghunt — Collective agency, at work"`).
- Visually, `/signin` is a bare white screen with `Email`, `Password`, `Sign in`, `Continue with Google`, and `Sign in with X` — no public sign-up button is exposed. Sign-in with X currently fails (the client bundle includes an `xUnavailable` state alongside `signInWithX`), and `stp` chose not to use Google sign-in.
- Public client bundle strings point to an invite-only early app behind the login gate: invitation codes, a lobby (`stag-lobby`) for published Stags and causes, English/Hebrew/Chinese localization, and agent / MCP server connection flows.
- **Wayback Machine check (`web.archive.org`):** Only one archived capture exists across the `staghunt.ai` domain — `29 Jul 2026 07:03` Brussels (`05:03:42 UTC`, `https://www.staghunt.ai/`), which was a static Vercel dark placeholder showing only the word `STAGHUNT` in monospace, with no sign-in route, no lobby, and no `"Collective agency, at work"` tagline. No captures exist between 29 Jul and 28 Dec 2026.
- **Follow-up:** Periodically check [staghunt.ai](https://staghunt.ai) and [staghunt.ai/signin](https://staghunt.ai/signin) to see whether X sign-in starts working and whether live background activity or early app functionality is already running.

### Downloader concept — cross-platform social video

- **Pain point:** Existing web aggregators for saving videos from Facebook, Instagram, TikTok, and Reddit are cluttered with intrusive ads and friction.
- **Idea:** One compliant, plug-and-play app covering the major social networks — click or paste a link to download cleanly and auto-save directly into a chosen folder on the phone.
- **Personal driver:** `stp` regularly receives video links from people on platforms where he does not hold an account, making saving those videos a recurring struggle.
- **Scope:** No claim of a large commercial market — even if it only ends up being a personal utility for `stp` himself, it may still be worthwhile over the long term.
- **Screenshots & cross-OS app home:** See [Draft 05 (`Downloader concept — cross-platform social video`)](05-wechat-super-app-cross-os-censorship-resistance-and-ai.md#downloader-concept--cross-platform-social-video-28-dec-2026).

## Sources

Listed at the top. Desk cross-reads: Drafts [01](01-structural-fee-market-and-miner-incentives.md), [02](02-tor-2-extra-internet-layer-on-kaspa.md), [03](03-mined-kas-to-kaspa-dollar-and-hardware-decentralization.md), [04](04-kaspa-dollar-minting-timing-and-locked-collateral-pool.md), and [05](05-wechat-super-app-cross-os-censorship-resistance-and-ai.md). [Disclaimer](../../DISCLAIMER.md).
