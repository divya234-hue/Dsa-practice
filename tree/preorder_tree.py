class Treenode:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None

root = Treenode(10)
root.left = Treenode(3)
root.right = Treenode(7)
root.left.left = Treenode(5)
root.right.right = Treenode(4)

def preorder(root):
    if root is None:
        return 
    print(root.val)
    preorder(root.left)
    preorder(root.right)
print("preorder travrsal is:")
preorder(root)
