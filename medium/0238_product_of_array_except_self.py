# LC 238 Product of Array Except Self (Medium)
# Pattern: prefix/suffix products
# Time O(n) | Space O(n)
# left[i] = product of everything before i, right[i] = everything after i.
# Both start at 1; save before multiplying so a position never includes itself.
# Next: O(1) extra space by storing left in answer and keeping right as one variable.

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        product_left = 1
        left = []

        product_right = 1
        right = [0] * len(nums)

        answer = []

        for i in range(len(nums)):
            left.append(product_left)
            product_left *= nums[i]

        for j in range(len(nums) - 1, -1, -1):
            right[j] = product_right
            product_right *= nums[j]

        for k in range(len(nums)):
            answer_i = left[k] * right[k]
            answer.append(answer_i)

        return answer