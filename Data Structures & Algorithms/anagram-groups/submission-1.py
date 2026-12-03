class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sor = {}

        for word in strs:
            x = "".join(sorted(word))
            if x in sor:
                sor[x].append(word)
            else:
                sor[x] = [word]
        final = []
        for value in sor.values():
            final.append(value)
        return final

        

            