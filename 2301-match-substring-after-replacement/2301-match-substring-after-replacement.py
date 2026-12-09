class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        mp = {}

        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)

        for i in range(len(s) - len(sub) + 1):
            match = True

            for j in range(len(sub)):
                if sub[j] != s[i + j]:
                    if sub[j] not in mp or s[i + j] not in mp[sub[j]]:
                        match = False
                        break

            if match:
                return True

        return False

        
        