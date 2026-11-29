class Treenode:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None
root = Treenode(20)
root.left = Treenode(9)
root.right = Treenode(59)
root.left.left = Treenode(5)
root.right.right = Treenode(78)

class Solution:
    def SearchBst(self,val,root):
        if root is None:
            return 
        if root.val == val:
            return root
        if val<root.val :
            return self.SearchBst(val,root.left)

        else:
            return self.SearchBst(val,root.right)