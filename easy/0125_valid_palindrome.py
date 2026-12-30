# LC 125 Valid Palindrome (Easy)
# Pattern: two pointers (left and right moving inwards)
# Time O(n) | Space O(1)
# Skip non-alphanumeric chars with .isalnum(); compare with .lower() per character.
# Tripped on: =+ vs +=, and forgetting to move both pointers after a match.

class Solution:
    def isPalindrome(self, s: str) -> bool:

        left = 0
        right = len(s) - 1

        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            
            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False
            
            left += 1
            right -= 1
            
        return True


