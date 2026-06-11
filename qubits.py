import numpy as np

ket0 = np.array([[1], [0]], dtype=complex)
ket1 = np.array([[0], [1]], dtype=complex)

ket_plus = (ket0 + ket1) / np.sqrt(2)

print("ket0 =")
print(ket0)

print("ket1 =")
print(ket1)

print("ket_plus =")
print(ket_plus)