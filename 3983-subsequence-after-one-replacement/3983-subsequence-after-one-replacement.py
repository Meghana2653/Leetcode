class Solution(object):
    def canMakeSubsequence(self, s, t):
        n, m = len(s), len(t)

        left = [0] * (n + 1)
        right = [0] * (n + 1)

        j = 0
        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1
            if j == m:
                break
            left[i + 1] = j + 1
            j += 1

        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1

        if left[n] != 0:
            return True

        for i in range(n):
            if i == 0 or left[i] != 0:
                if i == n - 1 or right[i + 1] != 0:
                    l = left[i] - 1 if i > 0 else -1
                    r = right[i + 1] if i < n - 1 else m
                    if r - l > 1:
                        return True

        return False