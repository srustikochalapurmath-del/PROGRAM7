import sys

scores = [float(x) for x in sys.argv[1:]]

total = sum(scores)
average = total / len(scores)
maximum = max(scores)
minimum = min(scores)

print("sum =", total)
print("average =", average)
print("maximum =",maximum)
print("minimum =",minimum)
