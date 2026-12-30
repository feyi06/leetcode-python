# LC 217 Contains Duplicate (Easy)
# Pattern: hashing (set)
# Time O(n) | Space O(n)
# A set removes duplicates, so if it's shorter than the list, something repeated.

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(set(nums)) < len(nums)

# Alternative: Counter, also O(n) time and space
# counts = Counter(nums)
# for num in counts:
#     if counts[num] >= 2:
#         return True
# return False

# Possible improvement: add to a set inside a loop and return True
# as soon as a number is already in it (stops early).