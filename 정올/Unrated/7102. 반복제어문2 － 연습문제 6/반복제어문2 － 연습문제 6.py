n = int(input())

even = 0
odd = 0

for i in range(n):
    x = int(input())
    if x % 2 == 0:
        even += 1
    else:
        odd += x
print(odd, even)