# LC 128 Longest Consecutive Sequence (Medium)
# https://leetcode.com/problems/longest-consecutive-sequence/
# Pattern: sort + compare neighbours
# Time: O(n log n)  Space: O(n)
# Tripped me up: reset count to 1 not 0; one number = run of 1

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        if not nums:
            return 0  

        sort_nums = sorted(set(nums), reverse=True)

        count = 1
        max_consec = 1

        for i in range(len(sort_nums) - 1):
            if sort_nums[i + 1] == sort_nums[i] - 1:
                count += 1

                if max_consec < count:
                    max_consec = count

            else:
                count = 1 
        
        return max_consec
            