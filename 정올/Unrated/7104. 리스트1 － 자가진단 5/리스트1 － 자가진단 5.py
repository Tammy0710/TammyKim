A = []
for i in range(5):
    n = int(input())
    A.append(n)

B = A[::-1]

C = B[::]
m = int(input())

C.append(m)
print("A =", A)
print("B =", B)
print("C =", C)