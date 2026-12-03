class Solution:
    def sortItems(self, n, m, group, beforeItems):

        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        def topo(graph, indegree):
            q = []

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            res = []

            while q:
                node = q.pop(0)
                res.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(res) == len(indegree):
                return res

            return []

        groupOrder = topo(groupGraph, groupIndegree)
        itemOrder = topo(itemGraph, itemIndegree)

        if not groupOrder or not itemOrder:
            return []

        groupItems = [[] for _ in range(m)]

        for item in itemOrder:
            groupItems[group[item]].append(item)

        ans = []

        for g in groupOrder:
            ans.extend(groupItems[g])

        return ans