class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dupe = []
        sor = {}
        master = []

        for word in strs:
            dupe.append("".join(sorted(word)))

        for i, word in enumerate(dupe):
            if word in sor:
                sor[word].append(strs[i])
            else:
                sor[word] = [strs[i]]
        for sub in sor.values():
            master.append(sub)

        return master
                

