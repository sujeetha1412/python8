class Polynomial:
    def __init__(self, coeffs):
        self.coeffs = coeffs   # List of coefficients
    def __mul__(self, other):
        result = [0] * (len(self.coeffs) + len(other.coeffs) - 1)
        for i in range(len(self.coeffs)):
            for j in range(len(other.coeffs)):
                result[i + j] += self.coeffs[i] * other.coeffs[j]
        return Polynomial(result)
    def display(self):
        terms = []
        for i in range(len(self.coeffs)):
            if self.coeffs[i] != 0:
                if i == 0:
                    terms.append(str(self.coeffs[i]))
                elif i == 1:
                    terms.append(str(self.coeffs[i]) + "x")
                else:
                    terms.append(str(self.coeffs[i]) + "x^" + str(i))
        return " + ".join(terms)
n1 = int(input("Enter degree of first polynomial: "))
coeff1 = []
print("Enter coefficients:")
for i in range(n1 + 1):
    coeff1.append(int(input()))
n2 = int(input("Enter degree of second polynomial: "))
coeff2 = []
print("Enter coefficients:")
for i in range(n2 + 1):
    coeff2.append(int(input()))
p1 = Polynomial(coeff1)
p2 = Polynomial(coeff2)
result = p1 * p2
print("First Polynomial:", p1.display())
print("Second Polynomial:", p2.display())
print("Multiplication Result:", result.display())