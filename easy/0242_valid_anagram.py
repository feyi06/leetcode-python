# LC 242 Valid Anagram (Easy)
# Pattern: hashing (Counter)
# Time O(n) | Space O(1) (at most 26 letters)
# Anagrams have exactly the same letter counts.

from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return Counter(s) == Counter(t)

# Alternative: sorting, O(n log n) time, O(n) space
# return sorted(s) == sorted(t)