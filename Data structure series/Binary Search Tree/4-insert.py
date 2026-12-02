class Node():
    def __init__(self,value):
        self.value = value
        self.left = None
        self.right = None

    def insert(self,current_number):
        if self.value == None:
            self.value = current_number
            return self
        else:
            if self.value == current_number:
                return self
            elif self.value > current_number:
                if self.left is None:
                    self.left = Node(current_number)
                    return self
                return self.left.insert(current_number)
                    
            else:
                if self.right is None:
                    self.right = Node(current_number)
                    return 
                return self.right.insert(current_number) 
tree = Node(12)
tree.insert(10)
tree.insert(14)
print(tree.left.value , tree.right.value)
tree.insert(7)
tree.insert(11)
print(tree.left.left.value , tree.left.right.value)
