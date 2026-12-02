class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False;
        
        dic = {}

        for char in s:
            dic[char] = dic.get(char, 0) + 1

        for char in t:
            if char in dic:
                dic[char] = dic.get(char) - 1
            else:
                return False
        for value in dic.values():
            if value != 0:
                return False
        return True
        