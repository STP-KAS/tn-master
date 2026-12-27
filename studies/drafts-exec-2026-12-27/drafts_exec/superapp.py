"""Draft 05 architecture prototype.

One process, many jobs, messages kept off the chain port. The agent proposes.
A person confirms. The agent has no spend key.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field


CHANNELS = (
    {
        "channel": "ubuntu",
        "person_can": "Install from a source they choose",
        "given_up": "The largest audience",
        "strict_build": True,
    },
    {
        "channel": "windows",
        "person_can": "Sideload, with SmartScreen in the way",
        "given_up": "A quiet first launch, unless the binary is signed",
        "strict_build": False,
    },
    {
        "channel": "macos",
        "person_can": "Sideload if they override Gatekeeper; smooth if notarized",
        "given_up": "Either friction, or the vendor scan",
        "strict_build": False,
    },
    {
        "channel": "android",
        "person_can": "Sideload, with Play Protect in the way",
        "given_up": "The easy store install",
        "strict_build": False,
    },
    {
        "channel": "ios",
        "person_can": "Store review, or a narrow legal alternative",
        "given_up": "The full feature set",
        "strict_build": False,
    },
)

# Decision for the open question, certainty C.
# The first job that must work with no chain is the message, because a pay-first
# build still has to prove it did not put the conversation on the chain.
# The first chain job is a payment the person confirms.
FIRST_LOCAL_JOB = "message"
FIRST_CHAIN_JOB = "confirmed_payment"


class ChainRefusal(PermissionError):
    pass


@dataclass
class ChainPort:
    """Records hashes and payment intents. Rejects message bodies."""

    log: list[dict] = field(default_factory=list)

    def commit(self, kind: str, document: bytes) -> bytes:
        if b"message-body:" in document:
            raise ChainRefusal("message body is not a chain record")
        digest = hashlib.sha256(document).digest()
        self.log.append({"kind": kind, "nbytes": len(document), "digest_len": len(digest)})
        return digest

    def pay(self, intent: dict, human_confirmed: bool) -> dict:
        if not human_confirmed:
            raise ChainRefusal("person has not confirmed")
        encoded = _canonical_intent(intent)
        digest = self.commit("payment_intent", encoded)
        return {"accepted_locally": True, "digest_len": len(digest)}


def _canonical_intent(intent: dict) -> bytes:
    # Stable, short, no free-text message field.
    if "body" in intent or "message" in intent:
        raise ChainRefusal("payment intent carries a message")
    parts = [
        str(intent["to_label"]),
        str(int(intent["amount_sompi"])),
        str(intent["purpose"]),
    ]
    return ("|".join(parts)).encode("utf-8")


@dataclass
class MessageStore:
    threads: dict[str, list[str]] = field(default_factory=dict)

    def append(self, thread_id: str, body: str) -> None:
        self.threads.setdefault(thread_id, []).append(body)

    def thread(self, thread_id: str) -> list[str]:
        return list(self.threads.get(thread_id, []))


@dataclass
class LocalAgent:
    """Suggests. Does not hold a key. `confirm_and_send` is the person's step."""

    store: MessageStore
    chain: ChainPort

    def draft_reply(self, thread_id: str) -> str:
        lines = self.store.thread(thread_id)
        if not lines:
            return "No thread yet."
        return f"Draft reply to {len(lines)} line(s). Person sends it."

    def summarize(self, thread_id: str) -> str:
        lines = self.store.thread(thread_id)
        return f"{len(lines)} line(s) in {thread_id}."

    def explain_fee(self, fee_sompi: int, mass: int) -> str:
        if mass <= 0:
            raise ValueError("mass")
        return f"Fee is {fee_sompi} sompi on {mass} grams, about {fee_sompi / mass:.4f} sompi per gram."

    def prepare_payment(self, to_label: str, amount_sompi: int, purpose: str) -> dict:
        if amount_sompi <= 0:
            raise ValueError("amount")
        return {
            "to_label": to_label,
            "amount_sompi": amount_sompi,
            "purpose": purpose,
            "needs_human_confirm": True,
        }

    def confirm_and_send(self, prepared: dict, human_confirmed: bool) -> dict:
        if "spend_key" in prepared or hasattr(self, "spend_key"):
            raise ChainRefusal("agent must not carry a spend key")
        return self.chain.pay(prepared, human_confirmed)


def has_spend_key(agent: LocalAgent) -> bool:
    return hasattr(agent, "spend_key")
