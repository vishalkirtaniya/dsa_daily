'''
    242. Valid Anagram

    Given two strings s and t, return true if t is an anagram of s, and false otherwise.

'''

class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False

        freq = {}

        for char in s:
            freq[char] = freq.get(char, 0) + 1
        
        for char in t:
            if char not in freq:
                return False
            freq[char] -= 1
            if freq[char] < 0:
                return False
            
        return True
    
print(Solution().isAnagram("anagram", "nagaram"))
print(Solution().isAnagram("rat", "car"))