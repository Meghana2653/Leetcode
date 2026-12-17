class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)

        if n <= 2:
            return n

        left = [2] * n
        right = [2] * n

       
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1

        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1

        ans = max(left[n-1], right[0])

        for i in range(n):

            if i >= 2:
                ans = max(ans, left[i-1] + 1)

            if i + 2 < n:
                ans = max(ans, right[i+1] + 1)

            if i > 0 and i < n-1:
                diff = nums[i+1] - nums[i-1]

                if diff % 2 == 0:
                    d = diff // 2

                    l = 1
                    r = 1

                    if i >= 2 and nums[i-1] - nums[i-2] == d:
                        l = left[i-1]

                    if i + 2 < n and nums[i+2] - nums[i+1] == d:
                        r = right[i+1]

                    ans = max(ans, l + 1 + r)

        return min(ans, n)


        """
        :type nums: List[int]
        :rtype: int
        """
        