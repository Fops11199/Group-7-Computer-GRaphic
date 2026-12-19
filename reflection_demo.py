"""Required reflection test from the COME5101 assignment."""
from transformations import reflect_about_line, apply_matrix

point = (4, 1)
reflected, matrix = reflect_about_line(point, m=1, c=1)
reflected_back, _ = reflect_about_line(reflected, m=1, c=1)

print("Line: y = x + 1")
print("Original point:", point)
print("Reflected point: ({:.6f}, {:.6f})".format(*reflected))
print("Reflected back: ({:.6f}, {:.6f})".format(*reflected_back))
print("Composite matrix:")
for row in matrix:
    print(["{:.6f}".format(value) for value in row])
