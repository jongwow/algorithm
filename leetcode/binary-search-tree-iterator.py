from typing import Optional

# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def inorder(root: Optional[TreeNode]):
    if root == None:
        return
    inorder(root.left)
    print(root.val)
    inorder(root.right)


class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.l = []
        self.i = 0

        def inorder(c: Optional[TreeNode]):
            if c == None:
                return
            inorder(c.left)
            self.l.append(c.val)
            self.i += 1
            inorder(c.right)
        inorder(root)

    def next(self) -> int:
        v = self.l[len(self.l)-self.i]
        self.i -= 1
        return v

    def hasNext(self) -> bool:
        return self.i != 0


# Your BSTIterator object will be instantiated and called as such:
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)),
                TreeNode(3, TreeNode(6)))
obj = BSTIterator(root)
param_1 = obj.next()
print(param_1)
param_2 = obj.hasNext()
print(param_2)
param_1 = obj.next()
print(param_1)
param_2 = obj.hasNext()
print(param_2)
param_1 = obj.next()
print(param_1)
param_2 = obj.hasNext()
print(param_2)
param_1 = obj.next()
print(param_1)
param_2 = obj.hasNext()
print(param_2)
param_1 = obj.next()
print(param_1)
param_2 = obj.hasNext()
print(param_2)
param_1 = obj.next()
print(param_1)
param_2 = obj.hasNext()
print(param_2)
