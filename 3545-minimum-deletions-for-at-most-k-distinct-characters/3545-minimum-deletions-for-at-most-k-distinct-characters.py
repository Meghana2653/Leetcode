class Solution(object):
    def minDeletion(self, s, k):
        count = {}

        for char in s:
            count[char] = count.get(char, 0) + 1

        freq = list(count.values())
        freq.sort()

        remove = len(freq) - k
        ans = 0

        for i in range(remove):
            ans += freq[i]

        return ans
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        