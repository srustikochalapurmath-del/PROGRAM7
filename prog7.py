import sys

scores = [float(x) for x in sys.argv[1:]]

total = sum(scores)
average = total / len(scores)

print("sum =", total)
print("average =", average)
