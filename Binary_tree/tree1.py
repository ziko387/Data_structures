# tree = 30 ,20 ,40 ,10 ,25 ,35 ,50

class Binary:
    def __init__(self,key):
        self.key = key
        self.left = None
        self.right = None



    def add_binary(node,key):
        
        if node is None:
            return Binary(key)
        
        if key < node.key:
            node.left = Binary.add_binary(node.left ,key)

        else:
            node.right = Binary.add_binary(node.right ,key) 


        return node 

    def serch_binary(node,key):
        if node is None:
            return None
        if key == node.key:
            return node
        if key < node.key:
            return Binary.serch_binary(node.left ,key)



    def preorder(node):
        if node is None:
            return
        
        print(node.key)
        Binary.preorder(node.left)
        Binary.preorder(node.right)

    def inorder(node):
        if node is None:
            return
        Binary.inorder(node.left)
        print(node.key)  
        Binary.inorder(node.right)


    def postorder(node):
        if node is None:
            return
        Binary.postorder(node.left)
        Binary.postorder(node.right)
        print(node.key) 


               
root = Binary(30)
Binary.add_binary(root,20)
Binary.add_binary(root,40)
Binary.add_binary(root,10)
Binary.add_binary(root,25)
Binary.add_binary(root,35)
Binary.add_binary(root,50)

print("preorder")
Binary.preorder(root)

print("inorder")
Binary.inorder(root)

print("postorder")
Binary.postorder(root)


result =Binary.serch_binary(root,10)
if result:
    print(result.key)

else:
    print("not found ")    
 

 


        

    