# LC 347 Top K Frequent Elements (Medium)
# Pattern: Counter + heap
# Time O(n log k) | Space O(n)
# Count each number, then heapq.nlargest picks the k with the highest counts.
# key=counts.get tells nlargest to compare numbers by their count.
# Still to try: bucket sort for O(n) time.

import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        counts = Counter(nums)

        return heapq.nlargest(k, counts, key=counts.get)