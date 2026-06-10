class Binary5:
    def __init__(self,key):
        self.key = key
        self.left = None
        self.right =None



    def add_item(root,key):
        case =Binary5(key)
        if root is None:
            return case

        sami= root

        while sami is not None:
            if sami.data >key and sami.left is not None:
                sami = sami.left

            elif sami.data < key and sami.right is not None:
                sami = sami.right

            else:
                break



            if  sami.data >key:
                sami.left = case

            else:
                sami.right = case

            return root


