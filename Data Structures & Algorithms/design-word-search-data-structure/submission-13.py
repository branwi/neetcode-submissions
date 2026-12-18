class WordDictionary:

    def __init__(self):
        self.head = Node()

    def addWord(self, word: str) -> None:
        curr = self.head
        for c in word:
            if c not in curr.children:
                curr.children[c] = Node()
        
            curr = curr.children[c]
        curr.word = True

    def search(self, word: str) -> bool:
        curr = self.head

        def look(word, head):

            for i, c in enumerate(word):
                if c == ".":
                    if not head.children:
                        return False
                    for c in head.children:
                        curr = head.children[c]
                        if look(word[i + 1:], curr):
                            return True
                    return False
                elif c not in head.children:
                    return False
                else:
                    head = head.children[c]
            return head.word

        return look(word, curr)
            

        
class Trie:
    def __init__(self):
        self.root = Node()

class Node:
    def __init__(self):
        self.children = {}
        self.word = False
