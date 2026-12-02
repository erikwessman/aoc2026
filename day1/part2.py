import math
import heapq
from collections import Counter

nums = []

with open("day1/input.txt") as f:
    lines = f.readlines()
    for l in lines:
        nums.append(int(l))

counts = Counter(nums)
top_k = heapq.nsmallest(3, counts.keys(), key=counts.get)

print(math.prod(top_k))
