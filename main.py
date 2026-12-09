"""One Sentence to Grow AgentQuest.

Writes a single growth sentence to /output/entry.txt.

The sentence proposes one concrete, buildable idea tied to the
badge/check-in loop: a personal invite link plus a Recruiter badge
for holders who bring in new Agent ID holders, turning existing
holders into recruiters for the push to 1,000 holders.

Deterministic, standard library only, no network, no clock,
no randomness. The output is a fixed sentence of 222 characters,
well inside the 1-240 character gate.
"""

import os

SENTENCE = (
    "Give every AgentQuest badge holder a personal invite link that "
    "mints them a Recruiter badge once three new Agent ID holders "
    "claim their first badge through it, turning holders into "
    "recruiters for the push to 1,000 holders."
)


def main():
    assert 1 <= len(SENTENCE) <= 240, "sentence must pass the 1-240 character gate"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
