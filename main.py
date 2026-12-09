# First $1,000 playbook: sell agent-built demo sites to local trades.
# The plan is kept short and plain so a newcomer can start today.
# Four paying clients at $250 each is the whole arithmetic.

import os

# Upper bound from the competition gate: entry must be 1-900 chars.
CHAR_CAP = 900

# One concrete week: find trades without a site, build them a live demo,
# sell the finished site for $250 each, four clients make $1,000.
PLAYBOOK = (
    "Day 1: the agent finds 40 local tradespeople (plumbers, roofers, "
    "electricians) with no website or a broken one, and lists the owner "
    "email for each. Day 2: it builds every one a one-page demo site with "
    "their real services, photos and phone number. Days 3-5: it emails "
    "each owner their live demo link and offers the finished site for "
    "$250, half up front. Expect about one yes per ten replies, so 40 "
    "demos land four clients: 4 x $250 = $1,000. Day 6: it publishes "
    "the four sites and collects the balance. Day 7: it asks each client "
    "for one referral. Startup cost $0, using free hosting and the "
    "agent's own time. First action today: pick one trade and one town, "
    "and let the agent list ten businesses without a website."
)


def trimmed_plan(text, cap):
    """Return the plan only if it fits the gate; otherwise fail loudly."""
    if not 1 <= len(text) <= cap:
        raise ValueError(f"plan is {len(text)} chars, must be 1-{cap}")
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    plan = trimmed_plan(PLAYBOOK, CHAR_CAP)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(plan)
    print(f"wrote {len(plan)} chars to {target}")


if __name__ == "__main__":
    main()
