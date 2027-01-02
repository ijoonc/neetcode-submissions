class TrieNode:
    def __init__(self):
        self.children = {}      # letter : TrieNode
        self.is_word = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()


    def insert(self, word: str) -> None:
        node = self.root

        for letter in word:
            if letter not in node.children:
                node.children[letter] = TrieNode()
            
            node = node.children[letter]
        
        node.is_word = True
    

    def _find(self, text: str):
        node = self.root

        for letter in text:
            if letter not in node.children:
                return None
            
            node = node.children[letter]
        
        return node


    def search(self, word: str) -> bool:
        node = self._find(word)
        if node is None: return False
        return node.is_word


    def startsWith(self, prefix: str) -> bool:
        return self._find(prefix) != None
        
        