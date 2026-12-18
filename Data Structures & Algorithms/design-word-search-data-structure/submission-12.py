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
                    for c in head.children:
                        if look(word[i + 1:], head.children[c]):
                            return True
                    return False
                elif c not in head.children:
                    return False
                else:
                    head = head.children[c]
            return head.word

        return look(word, curr)
            

class Node:
    def __init__(self):
        self.children = {}
        self.word = False
