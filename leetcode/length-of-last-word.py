class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        return len((list(filter(lambda x: x != '', s.split(" "))))[-1])
        return len(s.split(" ")[-1])


tcs = [
    "   fly me   to   the moon  "
]
for tc in tcs:
    print(Solution().lengthOfLastWord(tc))
