> **Experimental. We are just trying this.** [Disclaimer](../DISCLAIMER.md) · [tn-master](../README.md) · Kaspa Testnet-10 only; tKAS has no value.
>
> Paste this page on the small PC. That machine already has one TN10 node and a CPU miner. This page does not start a storm and it does not arm a sender.

# Public node

## What

One TN10 kaspad, the one already on that machine, with its peer port reachable by other TN10 nodes, and a few CPU miner threads on the same machine. RPC stays on that machine. Other people can peer with the node and use it for testnet work.

The public list is [tn10.kaspa.stream/nodes](https://tn10.kaspa.stream/nodes). A row there can lag. The local proof is an incoming peer in the log, then inbound peers that stay.

On 3 Dec 2026 the desk node had inbound peers with this setup. The same steps are for the small PC.

## Why

Testnet is where other people try things. A node they can reach is part of that. A few CPU threads keep a share of the hash on a network that is still mined by CPUs.

tKAS has no value. This is TN10 only. Never mainnet.

About a third of the hash is already a large share. On 3 Dec 2026 the desk's 8 threads reported about 16 MH/s while TN10 was near 48 MH/s. More than that is not the goal.

## How

Read the kaspad that is already running. Keep its appdir, its TN10 suffix, and its data. Change only what this page names. Start it again only when a flag has to change. Do not delete the data directory. Do not start a second TN10 kaspad. Do not start KaspaPublicNode.

### The node

- Testnet, network suffix 10, UTXO index on, one short user-agent comment.
- One listen flag, on every IPv4 interface, on the peer port that node already uses. That flag cannot be passed twice. In PowerShell, brackets in an unquoted argument are a wildcard, so quote the argument.
- gRPC and Borsh RPC listen on this machine only. Do not open RPC to the world.
- Leave UPnP on. Do not pass the flag that disables it.
- Do not pass an external-address flag as the first step. That flag can make the log say the address is publicly routable while no one connects.
- Start it detached, through PowerShell 7, not as a child of the agent session. A process the session owns is stopped when the session hits its time limit. On Windows, start it by `Win32_Process` Create of `pwsh -NoProfile -File` the start script. Wait until the node is synced and the DAA score is moving before the miner starts.
- Allow inbound TCP on the peer port in the firewall. Leave older kaspad program rules in place.
- If the node exits on a pruning fault, stop the miner first, keep the data, start the same node again, and wait until it is synced before the miner.

### Making it public

The node skips UPnP when it already sees a publicly routable local address. Two cases do that.

- A VPN adapter whose address looks public, even when it is not the default route. The node then advertises the VPN, and the router is never asked to forward the peer port. If that adapter is up at start, stop it, start the node, and bring the adapter back if the machine needs it. Do not leave it down without saying so.
- A global IPv6 address on the machine. The node adds it and can skip the router the same way.

After the start, read the log. The useful line is an incoming peer, then inbound peers that remain. An outside scan that says the peer port is open can be a stale forward to another machine. A log line that only says the external address is publicly routable is not enough.

If inbound peers stay, the node is public. Counts only after that: no address, no key, no seed, no transaction id, no peer, and no block hash on a page or in chat.

A tunnel is not this setup. Since 10 Oct the storms do not put a node behind a tunnel.

### The miner

Use the CPU miner already on the machine. On the desk that is kaspa-miner v0.2.7. One process. The log line "Launching: N cpu miners" means N threads.

Point it at this node's local gRPC, on testnet, at the mining address that machine already uses. Do not print that address. Eight threads was the count through 2 Dec 2026 and again on 3 Dec. Read the miner's own hashrate. Read the node's difficulty and how fast the blue score moves. Network hashes per second are about difficulty times 2 times blue blocks per second. Stay near a third. If eight threads is already there, leave them. If the share is far under a third, raise the thread count on that same process. Do not start a second miner. Do not start a GPU miner. One GPU is most of a CPU testnet.

On a quiet day the template is thin, so a gate that waits for a full template leaves the miner off. Run it ungated on a quiet public day.

On a payment load, gate it. Start it only when the template has at least 150 transactions. Stop it after two thin reads. The miner submits the template it was given. A thin template becomes empty blocks, the median block shrinks, and inclusion falls. Twelve threads, about 18.6 MH/s on 1 Dec 2026, did not raise unique inclusion. The payment hold does not need more hash than the gate's eight threads.

### A later load test

When the machine goes back to a load test, put the peer listen back on this machine only and disable UPnP. RPC was already local. Keep the one node and the existing data. Do not restart the node just to empty a mempool. Do not restart a stopped sender from an old coin file. Do not call a full UTXO list on a large treasury key.

## What not to write

Counts only, on any page or in chat: no address, no key, no seed, no transaction id, no peer, no block hash.
