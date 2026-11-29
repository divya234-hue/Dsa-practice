class Treenode:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None
root = Treenode(299)
root.left = Treenode(157)
root.right = Treenode(390)
root.left.left = Treenode(100)
root.right.right = Treenode(400)

class Solution:
    def insertintoBst(self,val,root):
        if root is None:
            return Treenode(val)
        if val < root.val:
            root.left= self.insertintoBst(val,root.left)
        else:
            root.right= self.insertintoBst(val,root.right)

        return root