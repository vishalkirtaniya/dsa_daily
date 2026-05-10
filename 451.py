'''
451. Sort Characters By Frequency

Given a string s, sort it in decreasing order based on the frequency of the characters. The frequency of a character is the number of times it appears in the string.

Return the sorted string. If there are multiple answers, return any of them.
'''

class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        frequency = {}
        new_str = ''

        for char in s:
            frequency[char] = frequency.get(char, 0) + 1
        
        sorted_items = sorted(frequency.items(), key=lambda x: x[1], reverse=True)

        for char, count in sorted_items:
            new_str += char * count

        return new_str

print(Solution().frequencySort("tree"))
print(Solution().frequencySort("cccaaa"))
print(Solution().frequencySort("Aabb"))
