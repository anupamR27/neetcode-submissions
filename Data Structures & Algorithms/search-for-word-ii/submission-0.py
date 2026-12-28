class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

    def addWord(self, word):
        curr = self

        for c in word:
            if c not in curr.children:
                curr.children[c] = TrieNode()

            curr = curr.children[c]

        curr.endOfWord = True


class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:

        root = TrieNode()

        for word in words:
            root.addWord(word)

        ROWS, COLS = len(board), len(board[0])

        res = set()
        visit = set()

        def dfs(r, c, node, word):

            if (r < 0 or c < 0 or
                r >= ROWS or c >= COLS or
                (r, c) in visit or
                board[r][c] not in node.children):
                return

            visit.add((r, c))

            node = node.children[board[r][c]]
            word += board[r][c]

            if node.endOfWord:
                res.add(word)

            dfs(r + 1, c, node, word)  # Down
            dfs(r - 1, c, node, word)  # Up
            dfs(r, c + 1, node, word)  # Right
            dfs(r, c - 1, node, word)  # Left

            visit.remove((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")

        return list(res)