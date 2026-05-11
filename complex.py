class Complex:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary
    def __str__(self):
        return f"{self.real} + {self.imaginary}i"
    def __add__(self, other):
        return Complex(self.real + other.real, self.imaginary + other.imaginary)
    def __sub__(self, other):
        return Complex(self.real - other.real, self.imaginary - other.imaginary)
r1, i1 = map(int, input("Enter first real and imaginary: ").split())
r2, i2 = map(int, input("Enter second real and imaginary: ").split())
c1 = Complex(r1, i1)
c2 = Complex(r2, i2)
print("___ADDITION___")
print(c1 + c2)
print("___SUBTRACTION___")
print(c1 - c2)
