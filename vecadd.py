# Dot product using loop

a = [1, 2, 3]
b = [4, 5, 6]

dot_product = 0
for i in range(len(a)):
    dot_product += a[i] * b[i]

print("Dot Product:", dot_product)
