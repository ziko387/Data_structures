class Binary4:
    def __init__(self,key):
        self.key =key
        self.left = None
        self.right = None

    def add (node,key):
        if node is None:
            return Binary4(key)
        if key < node.key:
            node.left =Binary4.add(node.left,key)
        else:
            node.right=Binary4.add(node.right,key)


        return node

