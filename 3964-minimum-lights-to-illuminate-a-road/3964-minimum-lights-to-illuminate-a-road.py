class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1

        count = 0
        coverage = 0
        extra_end = -1

        for i in range(n):
            coverage += diff[i]

            if coverage > 0 or i <= extra_end:
                continue

            count += 1

            # New bulb at i+1, or at n-1 near the boundary
            pos = min(i + 1, n - 1)
            extra_end = pos + 1

        return count

        """
        :type lights: List[int]
        :rtype: int
        """
        