'''
    151. Reverse Words in a String

    Given an input string s, reverse the order of the words.
    A word is defined as a sequence of non-space characters. The words in s will be separated by at least one space.
    Return a string of the words in reverse order concatenated by a single space.
    Note that s may contain leading or trailing spaces or multiple spaces between two words. The returned string should only have a single space separating the words. Do not include any extra spaces.
'''

class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        new_list = s.split()
        left = 0
        right = len(new_list) - 1
        while right > left:
            new_list[left], new_list[right] = new_list[right], new_list[left]
            left += 1
            right -= 1
        return " ".join(new_list)
    

print(Solution().reverseWords("the sky is blue"))
print(Solution().reverseWords("  hello world  "))
print(Solution().reverseWords("a good   example"))
             