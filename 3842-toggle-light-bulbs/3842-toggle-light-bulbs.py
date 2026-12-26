class Solution(object):
    def toggleLightBulbs(self, bulbs):
        arr = [False] * 101

        for num in bulbs:
            arr[num] = not arr[num]

        result = []

        for i in range(1, 101):
            if arr[i]:
                result.append(i)

        return result
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        