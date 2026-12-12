class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        if not subRoot:
            return True
        if not root:
            return False

        def same_tree(node, subnode):
            if not node and not subnode:
                return True

            if not node or not subnode:
                return False

            if node.val != subnode.val:
                return False

            return (same_tree(node.left, subnode.left) and
                    same_tree(node.right, subnode.right))

        nodes = [root]

        while nodes:
            node = nodes.pop()

            if node.val == subRoot.val:
                if same_tree(node, subRoot):
                    return True

            if node.left:
                nodes.append(node.left)

            if node.right:
                nodes.append(node.right)

        return False