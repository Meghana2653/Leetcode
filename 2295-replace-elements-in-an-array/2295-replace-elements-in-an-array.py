class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for old, new in operations:
            j = pos[old]
            nums[j] = new

            del pos[old]
            pos[new] = j

        return nums

        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        