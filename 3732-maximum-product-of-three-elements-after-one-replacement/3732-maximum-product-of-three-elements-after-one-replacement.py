class Solution(object):
    def maxProduct(self, nums):
        nums.sort(key=abs, reverse=True)

        product = nums[0] * nums[1]

        return abs(product) * 100000