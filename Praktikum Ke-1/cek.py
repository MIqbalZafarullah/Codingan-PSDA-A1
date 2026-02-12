ekspresi = "((a+b)*c("
stack = []
valid = True

for c in ekspresi:
    if c == "(":
        stack.append(c)
    elif c == ")":
        if len(stack) == 0:
            valid = False
            break
        stack.pop()

if len(stack) != 0:
    valid = False

if valid:
    print("Tanda kurung VALID")
else:
    print("Tanda kurung TIDAK VALID")
