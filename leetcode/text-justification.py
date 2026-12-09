from typing import List


class Solution:
    def calSpace(self, spaceNum: int, spaceLen: int) -> List[int]:
        print(spaceNum, spaceLen)
        if spaceLen == 0:
            return [spaceNum]
        base = spaceNum // spaceLen
        rest = spaceNum % spaceLen
        ans = []
        for i in range(spaceLen):
            ret = base
            if rest > 0:
                ret += 1
                rest -= 1
            ans.append(ret)
        return ans

    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        wordLines = [[]]
        # 한줄 한줄로 만들기
        prevLen = -1
        for word in words:
            prevLen += len(word) + 1
            if prevLen <= maxWidth:
                wordLines[-1].append(word)
            else:
                prevLen = len(word)
                wordLines.append([word])
        # print(wordLines)
        lines = []
        for i in range(len(wordLines)):
            wordLine = wordLines[i]
            line = ''
            if i == len(wordLines) - 1:
                line = ' '.join(wordLine)
                for _ in range(maxWidth - len(line)):
                    line += ' '
            else:
                wordLen = 0
                for word in wordLine:
                    wordLen += len(word)
                spaceNum = maxWidth - wordLen
                spaceCount = len(wordLine) - 1
                line = wordLine[0]
                if spaceCount == 0:
                    for _ in range(spaceNum):
                        line += ' '
                else:
                    spaces = self.calSpace(spaceNum, spaceCount)
                    for l in range(1, len(wordLine)):
                        for _ in range(spaces[l-1]):
                            line += ' '
                        line += wordLine[l]
            lines.append(line)

        return lines
        # if 마지막:
        # - 마지막의 경우 left' 'left' '....
        # else:
        # - 채울 수 있는 단어들만 거르고,
        # - evenly 채우기 -> lefts 가 많게.

        pass


class RefactoredSolution:
    def calculateBetweenSpaces(self, spaceNum: int, spaceLen: int) -> List[int]:
        base = spaceNum // spaceLen
        rest = spaceNum % spaceLen
        ans = []
        for i in range(spaceLen):
            ret = base
            if rest > 0:
                ret += 1
                rest -= 1
            ans.append(ret)
        return ans

    def groupByLine(self, words: List[str], maxWidth: int):
        wordLines = [[]]
        # 한줄 한줄로 만들기
        prevLen = -1
        for word in words:
            prevLen += len(word) + 1
            if prevLen <= maxWidth:
                wordLines[-1].append(word)
            else:
                prevLen = len(word)
                wordLines.append([word])
        return wordLines

    def textJustifyLeft(self, words: List[str], maxWidth: int):
        line = ' '.join(words)
        for _ in range(maxWidth - len(line)):
            line += ' '
        return line

    def textJustify(self, words: List[str], spaces: List[int]):
        line = words[0]
        for l in range(1, len(words)):
            for _ in range(spaces[l-1]):
                line += ' '
            line += words[l]
        return line

    def calculateWordLengths(self, words: List[str]):
        wordLen = 0
        for word in words:
            wordLen += len(word)
        return wordLen

    def isOneWordOneLine(self, cellCount: int):
        return cellCount == 0

    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:

        wordsGroupByLines = self.groupByLine(words, maxWidth)

        lines = []
        for i in range(len(wordsGroupByLines)):
            wordsInOneLine = wordsGroupByLines[i]
            line = ''
            if i == len(wordsGroupByLines) - 1:
                line = self.textJustifyLeft(wordsGroupByLines[i], maxWidth)
            else:
                sumOfWordLength = self.calculateWordLengths(words)
                sumOfSpacesBetween = maxWidth - sumOfWordLength
                cellOfSpacesBetween = len(wordsInOneLine) - 1

                if self.isOneWordOneLine(cellOfSpacesBetween):
                    line = wordsInOneLine[0]
                    for _ in range(sumOfSpacesBetween):
                        line += ' '
                else:
                    spaces = self.calculateBetweenSpaces(
                        sumOfSpacesBetween, cellOfSpacesBetween)
                    line = self.textJustify(wordsInOneLine, spaces)
            lines.append(line)

        return lines


tcs = [
    (["This", "is", "an", "example", "of", "text", "justification."], 16),
    (["What", "must", "be", "acknowledgment", "shall", "be"], 16),
    (["Science", "is", "what", "we", "understand", "well", "enough", "to", "explain",
     "to", "a", "computer.", "Art", "is", "everything", "else", "we", "do"], 20)

]

for tc in tcs:
    ans = Solution().fullJustify(tc[0], tc[1])
    print(ans)
