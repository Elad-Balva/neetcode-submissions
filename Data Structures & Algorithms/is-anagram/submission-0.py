class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        seen = [0] * 26
        letterPreFix = ord('a')
        for i in range(len(s)):
            seen[ord(s[i]) - letterPreFix] += 1
            seen[ord(t[i]) - letterPreFix] -= 1
        
        for x in seen:
            if x != 0:
                return False
        
        return True
        