counts = {}

with open("input.txt", encoding="utf-8") as file:
    for line in file:
        value = line.strip()
        counts[value] = counts.get(value, 0) + 1
# Still copies and sorts all 1,000,000 items before discarding 999,997 of them
top_three = sorted(counts.items(), key=lambda item: item[1], reverse=True)[:3]
least_three = sorted(counts.items(), key=lambda item: item[1])[:3]

total = 1
for key, value in top_three:
    total *= int(key)
print("Top three total:", total)

total = 1
for key, value in least_three:
    total *= int(key)
print("Least three total:", total)
