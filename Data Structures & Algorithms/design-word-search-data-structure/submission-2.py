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
        return

    def search(self, word, node: TrieNode = None):
        node = node if node else self.root
        if word is None:
            return False
        for index, char in enumerate(word):
            if char not in node.children:
                if char == "." and any(self.search(word[index+1:], node.children[i]) for i in node.children):
                    return True
                return False
            node = node.children[char]
        return node.is_end