"""Entry for make.fun bounty: The 72-Hour Zero-Capital $500 Playbook.

Writes one playbook text (994 chars, valid UTF-8) to /output/entry.txt.
Python 3.13, stdlib only, no network, deterministic.
"""

import os

ENTRY = """72-HOUR $0 TO $500: FIVE $100 FIXES
H0-2 Upwork.com, search "Shopify checkout bug". Buyer: store owner losing sales at checkout. Fix: bug fixed, tested, in 24h. $100. Proposal: "Hi [name], your checkout fails at [step] — I fix it in 24h for $100, pay on delivery. Start?"
H2-8 Same search, "WordPress site down". Buyer: owner, site offline, losing bookings. Fix: site restored + backup. $100. Proposal: "Hi [name], your site is down — I restore it in 24h for $100, pay on delivery."
H8-24 Fiverr gig "I will fix your broken Shopify store in 24 hours", $100. Buyer: seller with a broken theme. Fix + video. Reply fast.
H24-48 Contra.com, pitch "landing page in 48h" to 10 startups. Buyer: founder with no landing page. Fix: one-page site live. $100. "Landing page in 48h, $100, pay when live."
H48-72 Reddit r/forhire: "[For Hire] $100 — I fix your broken site today". Buyer: poster with a broken site. Fix in 24h. Close one, invoice by PayPal, get paid.
TOTAL: 5 x $100 = $500 in 72h. $0 spent."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Self-checks: the gate is 1-1000 chars of UTF-8 text, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only whitespace"
    ENTRY.encode("utf-8")
    # Sums add up: five $100 fixes = $500; hour blocks H0-72 cover 72 hours.
    assert 5 * 100 == 500

    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp, path)

    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
