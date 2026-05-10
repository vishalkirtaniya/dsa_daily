# 387. First Unique Character in a String

# Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.

class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        freq = {}

        for char in s:
            freq[char] = freq.get(char, 0) + 1

        for i, char in enumerate(s):
            if freq[char] == 1:
                return i
            
        return -1
    
print(Solution().firstUniqChar(s="leetcode"))
print(Solution().firstUniqChar(s="loveleetcode"))
print(Solution().firstUniqChar(s="aabb"))
