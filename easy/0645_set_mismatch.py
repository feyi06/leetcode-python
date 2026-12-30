# LC 645 Set Mismatch (Easy)
# Pattern: hashing (Counter)
# Time O(n) | Space O(n)
# Count each number from 1 to n: count 0 = missing, count 2 = duplicate.
# To tidy on re-solve: return [duplicate, missing] directly (no second loop).
# Better space: mark indices as negative in place for O(1) space.

from collections import Counter

class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:

        match_count = Counter(nums)
        final = []

        for i in range(1, len(nums) + 1):
            if i not in match_count:
                missing = i
            if match_count[i] >= 2:
                duplicate = i

        for num in nums:
            if num == duplicate:
                final.append(num)

        final[1] = missing

        return final