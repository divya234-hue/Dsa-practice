class treenode:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None
root = treenode(80)
root.left = treenode(89)
root.right = treenode(56)
root.left.left = treenode(46)
root.right.right = treenode(75)

def postorder(root):
    if root is None:
        return
    postorder(root.left)
    postorder(root.right)
    print(root.val)
print("postorder traversal is:")
postorder(root)
