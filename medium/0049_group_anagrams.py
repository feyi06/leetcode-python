# LC 49 Group Anagrams (Medium)
# Pattern: hashing (dict with sorted word as key)
# Time O(n * k log k) | Space O(n * k)   n = words, k = longest word
# Anagrams sort to the same string, so it works as a shared key.
# Key must be hashable: a list isn't, so the sorted letters are joined into a string.
# Better: a tuple of 26 letter counts as the key gives O(n * k).

from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        anagram_dict = defaultdict(list)

        for word in strs:
            key = "".join(sorted(word))
            anagram_dict[key].append(word)

        return list(anagram_dict.values())