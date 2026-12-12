
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.word = None


class Solution:
    def findWords(self, board, words):

        # 1. Build Trie
        root = TrieNode()

        for word in words:
            node = root

            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()

                node = node.children[char]

            node.is_end = True
            node.word = word

        rows, cols = len(board), len(board[0])
        result = []

        # 2. DFS + Backtracking
        def dfs(r, c, node):

            char = board[r][c]

            # Is this character in our Trie?
            if char not in node.children:
                return

            node = node.children[char]

            # Have we found a complete word?
            if node.is_end:
                result.append(node.word)
                node.is_end = False  # Avoid duplicates

            # Mark cell as visited
            board[r][c] = "#"

            # Explore four directions
            directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if board[nr][nc] != "#":
                        dfs(nr, nc, node)

            # Backtrack: restore original character
            board[r][c] = char

        # 3. Start DFS from every cell
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result
