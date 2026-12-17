import random

def make_draw(members, off_limits, max_tries=1000):
    # members: a list of names, e.g. ["Asha", "Ravi", "Meena"]
    # off_limits: pairs who can't draw each other, e.g. [("Asha", "Ravi")]

    if len(members) < 3:
        raise ValueError("Need at least 3 people for a draw.")

    # Turn each pair into a set so ("Asha","Ravi") also blocks ("Ravi","Asha")
    blocked = {frozenset(pair) for pair in off_limits}

    for _ in range(max_tries):
        receivers = members[:]        # copy of the list
        random.shuffle(receivers)     # shuffle the copy

        # Check every giver/receiver match
        valid = True
        for giver, receiver in zip(members, receivers):
            if giver == receiver or frozenset((giver, receiver)) in blocked:
                valid = False
                break

        if valid:
            return dict(zip(members, receivers))   # {giver: receiver}

    raise ValueError("No valid draw found. Check the off-limits pairs.")