class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        magDict = {}
        for c in magazine:
            if c in magDict:
                magDict[c] += 1
            else:
                magDict[c] = 1
        for c in ransomNote:
            if not (c in magDict):
                return False
            if magDict[c] <= 0:
                return False
            magDict[c] -= 1
        return True
