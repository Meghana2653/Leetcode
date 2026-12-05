class Solution(object):
    def resultingString(self, s):
        stack = []

        for ch in s:
            if stack and (ord(ch) - ord(stack[-1])) % 26 == 1 or stack and (ord(stack[-1]) - ord(ch)) % 26 == 1:
                stack.pop()
            else:
                stack.append(ch)

        return ''.join(stack)