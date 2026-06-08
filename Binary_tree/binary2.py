class Binary:
    def __init__(self,key):
        self.key = key
        self.left = None
        self.right = None

    def add(root,key):
        temp = Binary(key)

        if root is None:
            return temp
        

        lema = root

        while lema is not None:
            if lema.data > key and lema.left is not None:
                lema = lema.left

            elif lema.data < key and lema.right is not None:
                lema = lema.right

            else:
                break

        if lema.data >key:
            lema.left = temp

        else:
            lema.right = temp

        return root                 

        
    
        