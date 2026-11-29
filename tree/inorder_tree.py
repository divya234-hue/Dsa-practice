class TreeNode:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None
root = TreeNode(10)
root.left = TreeNode(6)
root.right = TreeNode(80)
root.left.left = TreeNode(70)
root.right.right = TreeNode(67)

def inorder(root):
    if root is None:
        return 
    inorder(root.left)
    print(root.val)
    inorder(root.right)
print("inorder travesal is:")
inorder(root)
