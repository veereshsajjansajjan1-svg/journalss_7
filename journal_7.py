# scores.py (main/master branch)

import sys

if len(sys.argv) < 2:
    print("No values provided!")
    sys.exit()

# Jenkins gives space-separated values → convert to array/list
scores = list(map(int, sys.argv[1].split()))

total = sum(scores)
avg = total / len(scores)
maximum = max(scores)
minimum = min(scores)

print("Scores Array:", scores)
print("Sum:", total)
print("Average:", avg)
print("Maximum:", maximum)
print("Minimum:", minimum)



