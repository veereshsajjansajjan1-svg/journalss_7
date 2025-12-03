import sys


if len(sys.argv) < 2:
    print("Error: No scores provided.")
    sys.exit()

scores = list(map(int, sys.argv[1].split()))

total = sum(scores)
avg = total / len(scores)
maximum = max(scores)
minimum = min(scores)

print("Sum of Scores:", total)
print("Average of Scores:", avg)
print("Maximum Score:", maximum)
print("Minimum Score:", minimum)
