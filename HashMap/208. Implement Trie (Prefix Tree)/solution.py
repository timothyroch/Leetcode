class Trie:

    class Node:
        def __init__(self, val=None, childs=None, isNil=False):
            self.val = val
            self.isNil = isNil
            self.childs = {} if childs is None else childs
        def addChild(self, child):
            if child is None:
                return
            self.childs[child.val] = child

    def __init__(self):
        self.root = self.Node(val="", childs=None, isNil=True)

    def insert(self, word: str) -> None:
        curr = self.root
        isDone = True
        for i in range(len(word)):
            c = word[i]
            if c in curr.childs:
                curr = curr.childs[c]
            else:
                isDone = False
                break
        if not isDone:
            for j in range(i, len(word)):
                npfix = self.Node(word[j])
                curr.addChild(npfix)
                curr = npfix

        curr.isNil = True

    def search(self, word: str) -> bool:
        curr = self.root
        for i in range(len(word)):
            c = word[i]
            if c in curr.childs:
                curr = curr.childs[c]
            else:
                return False
        return curr.isNil
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for i in range(len(prefix)):
            c = prefix[i]
            if c in curr.childs:
                curr = curr.childs[c]
            else:
                return False   
        return True     

