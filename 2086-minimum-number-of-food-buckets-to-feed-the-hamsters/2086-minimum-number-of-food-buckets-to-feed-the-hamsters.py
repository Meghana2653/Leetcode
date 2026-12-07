class Solution(object):
    def minimumBuckets(self, hamsters):
        arr = list(hamsters)
        count = 0

        for i in range(len(arr)):

            if arr[i] != 'H':
                continue

            # Already fed by left bucket
            if i > 0 and arr[i - 1] == 'B':
                continue

            # Place bucket on right if possible
            if i + 1 < len(arr) and arr[i + 1] == '.':
                arr[i + 1] = 'B'
                count += 1

            # Otherwise place bucket on left
            elif i > 0 and arr[i - 1] == '.':
                arr[i - 1] = 'B'
                count += 1

            else:
                return -1

        return count
