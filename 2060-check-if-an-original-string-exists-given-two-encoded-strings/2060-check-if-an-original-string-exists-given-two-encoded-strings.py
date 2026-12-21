class Solution(object):
    def possiblyEquals(self, s1, s2):
        n, m = len(s1), len(s2)
        seen = set()
        stack = [(0, 0, 0)]

        while stack:
            i, j, diff = stack.pop()

            if (i, j, diff) in seen:
                continue

            seen.add((i, j, diff))

            if i == n and j == m:
                if diff == 0:
                    return True
                continue

            # Read possible numbers from s1
            if i < n and s1[i].isdigit():
                num = 0
                k = i

                while k < n and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    stack.append((k + 1, j, diff + num))
                    k += 1

            # Read possible numbers from s2
            if j < m and s2[j].isdigit():
                num = 0
                k = j

                while k < m and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    stack.append((i, k + 1, diff - num))
                    k += 1

            # Consume a letter from s2
            if diff > 0 and j < m and s2[j].isalpha():
                stack.append((i, j + 1, diff - 1))

            # Consume a letter from s1
            elif diff < 0 and i < n and s1[i].isalpha():
                stack.append((i + 1, j, diff + 1))

            # Both sides have letters
            elif diff == 0 and i < n and j < m:
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j]:
                        stack.append((i + 1, j + 1, 0))

        return False
