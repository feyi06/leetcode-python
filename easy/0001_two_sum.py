# LC 1 Two Sum (Easy)
# Pattern: hashing (dict of complement -> index)
# Time O(n) | Space O(n)
# Store the number still needed (target - num); when it shows up, return both indices.
# Learnt: enumerate gives index and value together.

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        target_dict = {}


        for i, num in enumerate(nums):
            if num not in target_dict:
                target_dict[target - num] = i
            
            else:

                return [target_dict[num], i]

    

        
       