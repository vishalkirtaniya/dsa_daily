# 316. Remove Duplicate Letters

# Given a string s, remove duplicate letters so that every letter appears once and only once. You must make sure your result is the smallest in lexicographical order among all possible results.

class Solution(object):
    def removeDuplicateLetters(self, s):
        """
        :type s: str
        :rtype: str
        """
        last_index = {char: i for i, char in enumerate(s)}

        taken = set()
        stack = []

        for i, char in enumerate(s):

            if char in taken:
                continue
            
            while stack and stack[-1] > char and last_index[stack[-1]] > i:
                taken.remove(stack.pop())

            stack.append(char)
            taken.add(char)

        return ''.join(stack)
            
print(Solution().removeDuplicateLetters("bcabc"))
print(Solution().removeDuplicateLetters("cbacdcbc"))