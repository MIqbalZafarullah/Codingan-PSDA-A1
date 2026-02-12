kata = "cihuy"
stack = []

for huruf in kata:
    stack.append(huruf)

hasil = ""
while len(stack) > 0:
    hasil += stack.pop()

print("Kata asli :", kata)
print("Terbalik  :", hasil)
