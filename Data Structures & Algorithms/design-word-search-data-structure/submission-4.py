
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end = True

    def search(self, word, node=None):
        node = node if node is not None else self.root

        for index, char in enumerate(word):

            if char == ".":
                return any(
                    self.search(word[index + 1:], child)
                    for child in node.children.values()
                )

            if char not in node.children:
                return False

            node = node.children[char]
        return node.is_end
