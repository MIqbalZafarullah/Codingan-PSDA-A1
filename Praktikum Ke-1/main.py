print("=== SIMULASI UNDO DENGAN STACK ===")

stack = []

stack.append("Menulis A")
stack.append("Menulis B")
stack.append("Menulis C")

print("Aktivitas sekarang:", stack)

undo = stack.pop()
print("Undo:", undo)

undo = stack.pop()
print("Undo:", undo)

print("Aktivitas yang tersisa:", stack)


