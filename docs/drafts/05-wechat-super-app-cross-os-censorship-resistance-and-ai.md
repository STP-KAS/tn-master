# Draft 05: The "WeChat" One-App-for-All Super-App on the Extra Internet Layer (Cross-OS + Censorship Resistance + AI Agents)

> **Experimental. We are just trying this.** This is a draft, a random idea that popped up in stp's mind, logged openly so we can study it, even if it is delusional or unrealistic. It is a starting point. It is not finished research, not a peer-reviewed paper, not financial advice, and not a claim about what Kaspa core or any third party will ship. tKAS has no value. Testnet work stays on testnet.
>
> **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.
>
> **Certainty on this page: C** — opinion, draft idea, or open question — unless a sentence names a public source. [Disclaimer](../../DISCLAIMER.md) · [Index](README.md)

Logged 27 Dec 2026 from the morning voice note. There is no app in this commit.

## Premise

One application, on top of the extra layer in [Draft 02](02-tor-2-extra-internet-layer-on-kaspa.md), that does the jobs people currently split across many apps: messaging, payments, naming, browsing, and small tools. The "WeChat" in the title is the product shape stp reached for: one installed thing, many jobs. It is not a plan to copy WeChat's governance, WeChat's company, or WeChat's relationship to a state. The feature list is the analogy. The control structure is the thing this draft is trying to stay away from.

The layer underneath is still the Draft 02 split. Messages, pages, and files move off chain. Kaspa sees payments, name anchors, and commitments. A super-app that dumps the conversation onto L1 has already broken the layer it claims to sit on.

Pushback from governments, from app stores, and from OS vendors is assumed. The build order below is how this draft answers that pushback in advance, instead of discovering the store policy after the interface is done.

## Who the strict build is for

The full-gusto build, the one with the least censorship in the distribution path, targets Linux and in particular Ubuntu. A person can install a package, an AppImage, or a Flatpak from a source they chose. There is no vendor notarization desk in the default path. The laws where that person sits still apply to them. Their distro can still ship whatever defaults it wants. "Least censored distribution" is a statement about the software channel. It is not a promise that the app, or the person, is outside the law, and this desk will not write a guide for breaking the law.

We still want builds for macOS and Windows. They are everyday machines, and [Draft 02](02-tor-2-extra-internet-layer-on-kaspa.md) already put them in the first operating-system set. They are second in this note only on the censorship axis: each one adds a vendor that can warn, delay, or refuse.

**macOS.** The smooth path is Developer ID signing plus Apple notarization. Notarization means Apple receives the application and scans it. A build Apple will not notarize can still be opened by a person who overrides Gatekeeper, and that override has gotten more annoying over the years. We should document both paths and ship the override instructions as a plain fact of life. We should not describe the override as equivalent to installing a `.deb` on Ubuntu. If a feature cannot survive notarization, the Ubuntu build keeps it and the Mac build documents the gap.

**Windows.** Sideloading a normal application is ordinary. SmartScreen warns on unsigned or low-reputation binaries. A code-signing certificate reduces the warning and does not obligate us to use the Microsoft Store. Enterprise policy can still block the file. The Store is a gate we can decline. Declining it means we own updates ourselves, which is more work and fewer surprises from a reviewer.

**Android.** Sideloading is a setting the person can turn on. Play Protect warns. An OEM build or a country build can make the setting harder to find. Relative to iOS, Android still leaves much more room for a build that did not pass a store. Relative to Ubuntu, it is still someone else's phone platform, with a store that will be the path most users actually take. A Play Store build is a convenience build. The sideload build is the one that matches this draft's intent, and it should install without the store.

**iOS.** The default path is App Store review. Where the law forces a second marketplace, Apple's own checks still sit on that path. This draft will not promise the full-gusto feature set on iOS. Saying that in the first note is kinder than implying a phone icon and then cutting the features that made the app worth opening. Android and iOS do not belong in one "mobile" bucket for this project.

## What each channel is giving up

| Channel | What the person can do | What we give up |
| --- | --- | --- |
| Ubuntu / Linux | Install from a source they choose | The largest audience |
| Windows | Sideload, with SmartScreen in the way | A quiet first launch, unless we sign |
| macOS | Sideload if they override Gatekeeper; smooth if we notarize | Either friction, or Apple's scan |
| Android | Sideload, with Play Protect in the way | The easy Play install |
| iOS | App Store, or a narrow legal alternative | The full-gusto feature set |

The chain anchor underneath the app can be public and hard to erase. The binary is a file. A store, an OS vendor, or a government can pressure the file, the website that hosts it, or the person who ships it. Censorship resistance for this draft means: the strict build has a distribution path that does not require a reviewer's yes, the project says so, and the other builds admit where they bent. It does not mean the app is invisible, and it does not mean a public Kaspa name is a hidden service ([Draft 02](02-tor-2-extra-internet-layer-on-kaspa.md)).

## AI agents inside the app

stp wants AI in the same app, doing chores on the extra layer: Grok Bot, Muse, or some other local or remote model. The chores we would even consider, as a study, are boring ones. Draft a reply. Summarize a thread. Prepare a payment for the person to confirm. Watch a name. Explain a fee before it is paid.

Local model: the prompt stays on the machine. The model is weaker and the logs are ours. Remote model: the model is stronger, and the prompt, the contact graph, and the payment intent leave the machine for a vendor who can keep them, lose them, or be ordered to read them. A remote model is a new gate. It does not belong in the same sentence as censorship resistance unless we say that plainly.

An agent that can spend is a key-custody problem. This desk's rule is already that a seed is never shared and never pasted into a page. A study prototype, if one is ever built, uses worthless testnet tKAS and a key that can be thrown away. The person confirms a spend. The model proposes it. We do not start from an agent that sends on its own. Grok Bot and Muse are names the operator put on the table. This note does not claim either project has agreed to be embedded, and it does not claim a model vendor is a neutral public utility.

## What could break / honest pushback

- A super-app fails together. One bug, one compulsion order, or one bad update touches messages, money, and names at once. A small messenger plus a separate payer is easier to audit. The voice note wants one app. The cost of that want should stay visible.
- The WeChat analogy will be repeated without the governance sentence. Anyone summarizing this note should keep the sentence: the feature list is the analogy, and the control structure is what we are refusing.
- "Uncensored" will be read as "lawless". The sentence we mean is about the distribution channel. People remain under the law where they are. This page is not a circumvention manual.
- Desktop-first in Draft 02 and a super-app people will expect on a phone are in tension. Ubuntu as the strict build makes the tension sharper, because the audience is smaller. We keep the tension. We do not dissolve it by promising iOS parity.
- AI that "acts directly" will do something embarrassing or costly in public. Suggestion first, send second, is the only order that survives the first month. A model that holds a seed is out, including on testnet, because habits leak.
- Payments inside the app revive [Draft 01](01-structural-fee-market-and-miner-incentives.md) and [Draft 06](06-project-staghunt-oxford-union-and-price-psychology.md). If holders will not spend KAS while they are at a loss, the super-app has nothing to clear. An app with empty payments is a chat client with extra buttons.
- Kaspa core is not being asked to build this, and neither is Tencent.

## Open questions

- Which single job (message, pay, or name) is the one a Ubuntu build must do well before a second job is added?
- What is the notarization and SmartScreen behavior, this year, for an open-source binary signed with the cheapest certificate we would actually buy? That is a checklist, still undone.
- Which chores, if any, are safe for a local model with no spend key? Start the list at zero and add a chore only with a written failure mode.

## Addendum — 28 Dec 2026: "K-Tor project" cross-OS access, hardware link & modest home miner

Logged 28 Dec 2026 alongside [Draft 02's K-Tor addendum](02-tor-2-extra-internet-layer-on-kaspa.md#addendum--28-dec-2026-k-tor-project-access-paths--home-nodeminer-question) as additional scope to study in the coming weeks (with Grok Build, Grok Bot, and our own compute). **Not studied yet in this commit.** Working label: **K-Tor project** ([sixpack.wtf drafts](https://sixpack.wtf/drafts.html)).

- **Browser vs. app across every OS:** alongside the native-binary matrix above, study whether a simpler browser-style client (similar in UX to Tor Browser) or standalone app works across **Windows, macOS, Linux, iOS, Android, and other desktop/mobile OSes**, and where OS-level or store-level censorship would block or degrade each path.
- **All-in-one secure stack / dedicated home hardware link:** study whether a hardened all-in-one OS/software stack — or a small dedicated hardware device giving desktops and laptops a direct link to the K-Tor layer — could also act as a **Kaspa node and modest home miner** (intentionally low hash power).
  - **Rationale to test:** together with **Kaspa Stable Dollar (KSD)** (treated as an active study/simulation track rather than merely a draft), even a small home miner producing a trickle of KAS (a few KAS or less per week, depending on price) could cover light everyday activity inside the app such as messaging/chatting, give ordinary users direct access to hard money, and widen global network connectivity and security — while heavy usage is funded by larger miners or purchased KAS / KSD.
- **Honest pushback & alternatives:** explicitly test whether these paths are realistic or impractical ("delusional"), and compare them against other candidate architectures for the most secure, censorship-resistant direct access to an extra internet layer sequenced on Kaspa.

### Downloader concept — cross-platform social video (28 Dec 2026)

- **Pain point:** Saving videos from Facebook, Instagram, TikTok, Reddit, X, and YouTube currently means juggling ad-heavy web aggregators and a patchwork of separate browser bookmarks/shortcuts (illustrated below by `stp`'s own tools list and six-icon iOS "Donwloaders" folder).
- **Idea:** One compliant, plug-and-play cross-OS utility (or module inside the app) covering the major social networks — click or paste a link to download cleanly and auto-save directly into a chosen folder on the phone.
- **Personal driver:** `stp` regularly receives video links from people on platforms where he holds no account, making saving them a recurring struggle.
- **Scope:** No claim of a large commercial market — even if it only ends up being a personal utility for `stp` himself, it may still be worthwhile over the long term.
- **Existing tools & native platform options noted:** `tvdl 4.1.0` (for X) is part of the current workaround set. Native downloads are already easy on X with a blue-checkmark (X Premium) account, and likely also available on YouTube with a paid subscription — though those still require holding paid accounts per platform and do not solve receiving links from networks where the user has no account.

![Patchwork list of web downloader links](assets/2026-12-28-downloader-tools-list.png)

![iOS folder with six separate downloader shortcuts](assets/2026-12-28-iphone-downloaders-folder.png)

## Sources

- The layer this app would sit on: [Draft 02](02-tor-2-extra-internet-layer-on-kaspa.md)
- Names the app would have to choose among: KNS, K, and dotk, linked from Draft 02
- K-Tor project draft index: [sixpack.wtf/drafts.html](https://sixpack.wtf/drafts.html)
- [Disclaimer](../../DISCLAIMER.md)
