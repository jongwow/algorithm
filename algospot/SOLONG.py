import os


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.id = -1
        self.first = -1


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str, id: int) -> None:
        current = self.root
        for ch in word:
            if ch not in current.children:
                current.children[ch] = TrieNode()
            if current.children[ch].first == -1:
                current.children[ch].first = id
            current = current.children[ch]
        current.is_end_of_word = True
        current.id = id

    def typing(self, word: str, id: int) -> int:
        current = self.root
        typingNum = 0
        for ch in word:
            typingNum += 1
            if current.children[ch].first == id:
                return typingNum+1
            current = current.children[ch]
        return typingNum

    def search(self, word: str) -> TrieNode:
        current = self.root
        for ch in word:
            if ch not in current.children:
                return None
            current = current.children[ch]
        return current

    def exist(self, word: str) -> bool:
        current = self.root
        for ch in word:
            if ch not in current.children:
                return False
            current = current.children[ch]
        return current.is_end_of_word


def solve(meta: str, data: str):
    n, m = [int(line) for line in meta.split(" ")]
    i = 0
    # h = sorted(d.items(), key=lambda x: x[1], reverse=True)
    d = {}
    trie = Trie()
    for i in range(n):
        k, v = data[i].split(" ")
        d[k] = int(v)
    g = sorted(d.items(), key=lambda x: x[1], reverse=True)
    idx = 0
    # print(g)
    for k, v in g:
        print(k, v)
        trie.insert(k, idx)
        idx += 1
    idx = 0
    sentence = data[-1]
    words = sentence.split(" ")
    cnt = 0

    for word in words:
        node = trie.search(word)
        if node is not None and node.is_end_of_word:
            cnt += trie.typing(word, node.id)
        else:
            cnt += len(word)
        idx += 1
    return cnt+idx-1


with open(os.path.abspath(__file__).replace('.py', '.txt'), 'r') as file:
    lines = file.readlines()
    lines = [line.strip() for line in lines]
    tc = int(lines[0])
    lines = lines[1:]
    while tc > 0:
        tc -= 1
        n, m = [int(line) for line in lines[0].split(" ")]
        answer = solve(lines[0], lines[1:n+2])
        lines = lines[n+2:]
        print('answer =', answer)
