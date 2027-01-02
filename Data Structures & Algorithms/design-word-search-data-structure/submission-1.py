class TrieNode:

    def __init__(self):
        self.letters = {}    # letter: TrieNode
        self.is_word = False


class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
        

    def addWord(self, word: str) -> None:
        node = self.root

        for letter in word:
            if letter not in node.letters:
                node.letters[letter] = TrieNode()
            
            node = node.letters[letter]
        
        node.is_word = True
        

    def search(self, word: str) -> bool:
        def dfs(node, start):
            for index in range(start, len(word)):
                letter = word[index]

                if letter == ".":
                    for child in node.letters.values():
                        if dfs(child, index + 1):
                            return True
                    
                    return False
                
                if letter not in node.letters:
                    return False
                
                node = node.letters[letter]
            
            return node.is_word
        
        return dfs(self.root, 0)
        
