# =========================
# Class Node
# =========================
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# =========================
# Class LinkedList
# =========================
class LinkedList:
    def __init__(self):
        self.head = None

    # Traversal
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    # Insert di depan
    def insert_front(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Insert di belakang
    def insert_back(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    # Insert di tengah (posisi)
    def insert_at(self, data, pos):
        new_node = Node(data)
        temp = self.head

        for i in range(pos - 1):
            if temp is None:
                return
            temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

    # Searching
    def search(self, key):
        temp = self.head
        while temp:
            if temp.data == key:
                return True
            temp = temp.next
        return False

    # Delete
    def delete(self, key):
        temp = self.head

        if temp and temp.data == key:
            self.head = temp.next
            return

        prev = None
        while temp and temp.data != key:
            prev = temp
            temp = temp.next

        if temp is None:
            return

        prev.next = temp.next

    # Update
    def update(self, old, new):
        temp = self.head
        while temp:
            if temp.data == old:
                temp.data = new
                return
            temp = temp.next


# =========================
# Pemakaian Program
# =========================
ll = LinkedList()

print("Tambah data:")
ll.insert_back(10)
ll.insert_back(20)
ll.insert_back(30)
ll.display()

print("\nTambah di depan:")
ll.insert_front(5)
ll.display()

print("\nTambah di posisi 2:")
ll.insert_at(25, 2)
ll.display()

print("\nHapus 20:")
ll.delete(20)
ll.display()

print("\nUpdate 30 jadi 99:")
ll.update(30, 99)
ll.display()

print("\nCari 25:")
print(ll.search(25))