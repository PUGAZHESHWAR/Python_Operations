class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class SingleLinkedList:
    def __init__(self):
        self.head = None
    
    def is_empty(self):
        if self.head is None:
            print("The Linked List is Empty")
            return
        print("The Linked List has a Data")
    
    def insert(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        
    def display(self):
        current_node = self.head
        if not current_node:
            print("The Linked is Empty")
            return
        while current_node:
            print(current_node.data,end="")
            if current_node.next:
                print(" -> ",end="")
            current_node = current_node.next
        print()
    
    def insert_at_Start(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
            
    def delete(self,key):
        if self.head is None:
            print("The List is Empty")
            return
        
        if self.head.data == key:
            self.head = self.head.next
            return
        
        current = self.head
        prev= None
        while current:
            if current.data == key:
                prev.next = current.next
                return
            prev = current
            current = current.next
        print("Not Found")
        return
    
    def insert_after_the_node(self,data,key):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head        
        while current:
            if current.data == key:
                new_node.next = current.next
                current.next = new_node
            current = current.next
    
    def insert_before_the_node(self,data,key):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        if self.head.data == key:
            new_node.next = self.head
            self.head = new_node
            return
        current = self.head   
        prev = None     
        while current:
            if current.data == key:
                new_node.next = current
                prev.next = new_node
            prev = current
            current = current.next
    
    
if __name__ == "__main__":
    sll = SingleLinkedList()
    sll.is_empty()
    sll.display()
    sll.insert(10)
    sll.insert(20)
    sll.insert(30)
    sll.insert(40)
    sll.insert(50)
    sll.display()
    sll.insert_at_Start(90)
    print("----------------")
    sll.display()
    sll.insert_after_the_node(75,90)
    sll.insert_after_the_node(78,50)
    sll.delete(78)
    sll.display()
    sll.insert_before_the_node(67,75)
    sll.insert_before_the_node(67,90)
    sll.display()
    