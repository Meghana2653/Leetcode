class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        for a, b in pairs:
            parent[find(a)] = find(b)

        groups = {}
        for i, ch in enumerate(s):
            root = find(i)
            groups.setdefault(root, []).append(ch)
        for g in groups.values():
            g.sort(reverse=True)
        res = []
        for i in range(len(s)):
            res.append(groups[find(i)].pop())
        return ''.join(res)
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        