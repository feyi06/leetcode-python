# LC 167 Two Sum II - Input Array Is Sorted (Medium)
# Pattern: two pointers (from both ends)
# Time O(n) | Space O(1)
# Sorted array: sum too big -> move right in; too small -> move left in.
# The return goes under else, so it only runs when the sum equals the target.
# Answer is 1-indexed, so add 1 to both positions.
# Alternative: binary search for (target - num) for each num, O(n log n).

class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        left = 0
        right = len(numbers) - 1

        while left < right:
            if numbers[left] + numbers[right] > target:
                right -= 1
            elif numbers[left] + numbers[right] < target:
                left += 1
            else:
                answer = [left + 1, right + 1]
                return answer