from draw import make_draw

members = ["Asha", "Ravi", "Meena", "Kiran", "Divya"]
off_limits = [("Asha", "Ravi")]

# Run the draw 1000 times and check every result is valid
for _ in range(1000):
    result = make_draw(members, off_limits)
    for giver, receiver in result.items():
        assert giver != receiver, "Someone drew themselves!"
        assert {giver, receiver} != {"Asha", "Ravi"}, "Off-limits pair matched!"

print("Example draw:", make_draw(members, off_limits))
print("All 1000 draws were valid.")

# Impossible case: with 3 people, all pairs blocked
try:
    make_draw(["A", "B", "C"], [("A", "B"), ("B", "C"), ("A", "C")])
except ValueError as e:
    print("Impossible case handled:", e)