"""The 72-Hour Zero-Capital $500 Playbook.

Writes one tight playbook to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). The playbook shows a solo
developer with $0 upfront capital how to use an AI coding assistant
to earn a first $500 within 72 hours, paid on completion.
"""

import os
import sys

PLAYBOOK = (
    "72-HOUR $0-TO-$500 PLAYBOOK\n"
    "Offer: 24h landing-page rescue - rewrite + rebuild + 3 onboarding "
    "emails - $250, pay on delivery via Stripe payment link. "
    "2 clients x $250 = $500.\n"
    "Buyer: indie SaaS founders at $500-5k MRR whose landing page "
    "converts under 1%.\n"
    "H0-6: X search 'indie hacker SaaS' + Indie Hackers 'Looking for "
    "work' + Reddit r/forhire post; list 20 founders; DM 10.\n"
    "Script: 'Saw [product] - your page buries the value prop. I rebuild "
    "landing pages in 24h for $250, pay only when it ships. Want a free "
    "2-min teardown video?'\n"
    "H6-24: Build the teardown + demo for the first responder with your "
    "AI assistant; send it.\n"
    "H24-48: Deliver client 1, send the Stripe link, collect $250.\n"
    "H48-72: Repeat for client 2, collect $250. Total: $500 in 72h, "
    "$0 upfront."
)


def validate(text: str) -> None:
    """Gate: 1-1000 chars, names $500, and the prices add up."""
    if not text.strip():
        raise ValueError("playbook is empty or only whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"playbook is {len(text)} chars, must be 1-1000")
    if "$500" not in text:
        raise ValueError("playbook must name the $500 target")
    if "2 clients x $250 = $500" not in text:
        raise ValueError("playbook must show the prices adding up")
    if "$0 upfront" not in text:
        raise ValueError("playbook must start from $0 upfront")
    if "72h" not in text:
        raise ValueError("playbook must name the 72-hour window")
    if "Script: '" not in text:
        raise ValueError("playbook must include a verbatim outreach script")
    if text.count("$250") < 3:
        raise ValueError("playbook must price both clients at $250")
    if "Stripe" not in text:
        raise ValueError("playbook must name the payment channel")


def main() -> int:
    validate(PLAYBOOK)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAYBOOK)
    os.chmod(path, 0o644)
    print(PLAYBOOK)
    print(f"\n[chars: {len(PLAYBOOK)}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
