def rotate(x, y, z):
    return (z, x, y)

a = "Doug"
b = 22
c = 1984

a, b, c = rotate(a, b, c)
print("After 1st call:", a, b, c)

a, b, c = rotate(a, b, c)
print("After 2nd call:", a, b, c)

a, b, c = rotate(a, b, c)
print("After 3rd call:", a, b, c)
