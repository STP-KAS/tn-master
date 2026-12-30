> [tn-master](../README.md) · **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md)

# Applied DAG Knight, 30 Dec 2026

Closed-lab reading of the applied specification and the `dagknight` branch. No public test network was contacted. No mainnet. No block was mined in the window this page covers. Not a rate.

Public study: [kaspa-dagknight-study](https://github.com/STP-KAS/kaspa-dagknight-study).

## Pins

| Source | Commit | Commit time (UTC) | Subject |
| --- | --- | --- | --- |
| kaspanet/dk-applied `master` | `2e53dd7df721ffc436ff29a03ce7f09a54504d45` | 2026-12-30 20:13:43 | `initial publication` (only commit) |
| kaspanet/rusty-kaspa `dagknight` | `9e266408ab010890f31fb47a17571628010686e4` | 2026-12-30 01:38:17 | `DAGKnight reroute logic (#1200)` |

`master...dagknight` at that tip: 134 commits ahead, 25 behind, 90 files, status diverged. The spec commit is newer than the branch tip.

Michael Sutton, 30 Dec 2026 21:02:24 UTC, [2138380205916103077](https://x.com/michaelsuttonil/status/2138380205916103077), and the reply [2138380208923378005](https://x.com/michaelsuttonil/status/2138380208923378005). He names Diamond coloring, rerouting, an incremental UMC algorithm, a weak-conflict shortcut, a pruning design, and integration with rewards and difficulty adjustment. He says the Rust branch was aimed at a test network that is not public, and that this publication is not launching that network.

## Build

Release build of `kaspad` and `rothschild` from that Rust pin, locked, six jobs.

| Step | Start | End | Exit |
| --- | --- | --- | --- |
| First attempt, no libclang path | 22:16:05 +01:00 | 22:17:50 +01:00 | 101, bindgen could not find libclang |
| Second attempt, libclang set, no protoc | 22:19:40 +01:00 | 22:21:56 +01:00 | 101, `kaspa-p2p-lib` could not find protoc |
| Third attempt, libclang and protoc 29.3 both set | 22:22:31 +01:00 | 22:26:06 +01:00 | 0, release profile, 3m 34s |

`kaspad` sha256 `4C34B5FC73349C0CCE377AA1CD8DA81BBCE24168739C4E49EC73F76961BCBC05`. `rothschild` sha256 `28FD36FD120794A60875E978ED08C9768012602E7AFEF4C54554C6A8CC8B17CC`. Source HEAD at the build was the pin above. Free disk after the build: 39.85 GB at 22:26:18 +01:00. The already-running public-testnet processes were not restarted.

## Cross-audit, before any node

An independent pass of the two pins held the activation serde (`0` is always-on), the integer rank search, the missing-rank reroute skip, cascade acceptance from a non-negative virtual score, the square-root work deficit inside that score, the absence of the note's unit-count allowance on the live path, the conjectured witness cap, the absence of the 30 Sep weak-conflict cut, the pruning deletions, and the mainnet panic.

One draft claim failed. A full packet does not stop Diamond search in this pin. The single-parent return and the score cutoff do exist.

Header blue work is the topology store. Header blue score is the coloring store, the fixed-width count along the DAG Knight selected parent. Both use the same block-rate `ghostdag_k`. There is no info log that the v2 sink search is on. The check is a block whose coloring selected parent differs from its topology selected parent.

Closed network, both readings: `--devnet` plus an override file whose only field is `dagknight_activation` set to `0`. The suffix the branch reserved for its unpublished test network is a different genesis. This lab does not use that id.

## Process starts

Value flags on this pin require `=`. At 22:26:49 +01:00 a start with a space after `--listen` exited before it opened a socket.

At 22:27:30 +01:00 a start with an unspecified listen address reached gRPC, P2P, and both wRPC sockets. The log then recorded publicly routable interface addresses into the local store, on the network's default peer port, which is not the configured listen port. DNS seeding was off and UPnP was off. Outbound target was 0. The process was stopped at about 22:28 +01:00. No block was mined. The fresh datadir was deleted. The raw addresses are not in this page. Local note for stp: `EMAIL-STP-FINDING.md` on the desk, not in this repo.

At 22:28:32 +01:00 the replacement process bound the private LAN address. The log after that banner has no publicly-routable line. gRPC and both wRPC sockets are loopback. Outbound target is 0. Inbound slots are 1. The inbound firewall allow for this binary, Private profile only, was refused by the OS at 22:26 (`Access is denied`). Loopback on this host does not need it. A second machine cannot connect until that rule exists.

## Not in this page

No miner was attached. No wallet was created. No transaction was submitted. No second node was started. Highest observed under this setup: the process reached its listen sockets, and one of those starts wrote public interface addresses into a datadir that was then deleted. That is not a consensus measurement.
