class Binary4:
    def __init__(self,key):
        self.key = key
        self.left =None
        self.right= None

    def add_Binary (root,key):
        temp = Binary4(key) 

        if root is None:
            return temp

        cros =root

        while cros is not None:
            if cros.data > key and cros.left is not None:
                cros = cros.left
            elif cros.data < key and cros.right is not None:
                cros = cros.right

            else:
                break


            if cros.data > key:
                cros.left = temp
            else:
                cros.right =temp 

            return root                  




        