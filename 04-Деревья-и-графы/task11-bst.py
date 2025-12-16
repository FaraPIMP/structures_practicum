class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = TreeNode(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = TreeNode(value)
            else:
                self._insert_recursive(node.left, value)
        else:
            if node.right is None:
                node.right = TreeNode(value)
            else:
                self._insert_recursive(node.right, value)

    def search(self, value):
        return self._search_recursive(self.root, value)

    def _search_recursive(self, node, value):
        if node is None:
            return False
        if node.value == value:
            return True
        elif value < node.value:
            return self._search_recursive(node.left, value)
        else:
            return self._search_recursive(node.right, value)

    def delete(self, value):
        self.root = self._delete_recursive(self.root, value)

    def _delete_recursive(self, node, value):
        if node is None:
            return None
        
        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            min_larger_node = self._find_min(node.right)
            node.value = min_larger_node.value
            node.right = self._delete_recursive(node.right, min_larger_node.value)
        
        return node

    def _find_min(self, node):
        while node.left is not None:
            node = node.left
        return node

    def inorder(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)

    def preorder(self):
        result = []
        self._preorder_recursive(self.root, result)
        return result

    def _preorder_recursive(self, node, result):
        if node:
            result.append(node.value)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)

    def postorder(self):
        result = []
        self._postorder_recursive(self.root, result)
        return result

    def _postorder_recursive(self, node, result):
        if node:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append(node.value)

    def is_balanced(self):
        return self._check_balance(self.root) != -1

    def _check_balance(self, node):
        if node is None:
            return 0
        
        left_height = self._check_balance(node.left)
        if left_height == -1:
            return -1
        
        right_height = self._check_balance(node.right)
        if right_height == -1:
            return -1
        
        if abs(left_height - right_height) > 1:
            return -1
        
        return max(left_height, right_height) + 1

    def height(self):
        return self._height_recursive(self.root)

    def _height_recursive(self, node):
        if node is None:
            return 0
        return max(self._height_recursive(node.left), 
                   self._height_recursive(node.right)) + 1

    def visualize(self, node=None, prefix="", is_tail=True):
        if node is None:
            node = self.root
        
        if node is None:
            print("Дерево пустое")
            return
        
        print(prefix + ("└── " if is_tail else "├── ") + str(node.value))
        
        children = []
        if node.left:
            children.append(('L', node.left))
        if node.right:
            children.append(('R', node.right))
        
        for i, (label, child) in enumerate(children):
            is_last = (i == len(children) - 1)
            extension = "    " if is_tail else "│   "
            self.visualize(child, prefix + extension, is_last)


if __name__ == "__main__":
    bst = BinarySearchTree()
    
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 65]
    print("Вставка значений:", values)
    for val in values:
        bst.insert(val)
    
    print("\nСтруктура дерева:")
    bst.visualize()
    
    print("\nIn-order обход:", bst.inorder())
    print("Pre-order обход:", bst.preorder())
    print("Post-order обход:", bst.postorder())
    
    print(f"\nВысота дерева: {bst.height()}")
    print(f"Сбалансировано: {bst.is_balanced()}")
    
    print("\nПоиск значений:")
    for val in [40, 100, 10]:
        found = bst.search(val)
        print(f"  {val}: {'Найдено' if found else 'Не найдено'}")
    
    print("\nУдаление 30...")
    bst.delete(30)
    print("In-order после удаления:", bst.inorder())
    
    print("\nСтруктура дерева после удаления:")
    bst.visualize()
    
    print("\n" + "="*50)
    print("Тест несбалансированного дерева:")
    unbalanced_bst = BinarySearchTree()
    for val in [1, 2, 3, 4, 5]:
        unbalanced_bst.insert(val)
    
    print("\nСтруктура несбалансированного дерева:")
    unbalanced_bst.visualize()
    print(f"Сбалансировано: {unbalanced_bst.is_balanced()}")
