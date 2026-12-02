class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def sortString(s: str) -> str:        
            letters = [0] * 26
            letterPreFix = ord('a')
            for i in range(len(s)):
                letters[ord(s[i]) - letterPreFix] += 1
            newStr = ""
            for i, count in enumerate(letters):
                for _ in range(count):
                    newStr += chr(letterPreFix + i)
            return newStr
        
        seenStrs = {}
        for s in strs:
            sortedS = sortString(s)
            if sortedS not in seenStrs:
                seenStrs[sortedS] = [s]
            else:
                seenStrs[sortedS].append(s)
        
        return list(seenStrs.values())
    