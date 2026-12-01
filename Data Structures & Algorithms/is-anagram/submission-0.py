class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}
        for char in s:
            seen[char] = seen.get(char, 0) + 1
        
        for char in t:
            if char in seen:
                seen[char] = seen.get(char) - 1
            else:
                return False

        for value in seen.values():
            if value != 0:
                return False
        return True
