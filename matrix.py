class Matrix:
    def __init__(self, mat):
        self.mat = mat
    def __add__(self, other):
        result = []
        for i in range(len(self.mat)):
            row = []
            for j in range(len(self.mat[0])):
                row.append(self.mat[i][j] + other.mat[i][j])
            result.append(row)
        return Matrix(result)
    def __sub__(self, other):
        result = []
        for i in range(len(self.mat)):
            row = []
            for j in range(len(self.mat[0])):
                row.append(self.mat[i][j] - other.mat[i][j])
            result.append(row)
        return Matrix(result)
    def __mul__(self, other):
        result = []
        for i in range(len(self.mat)):
            row = []
            for j in range(len(other.mat[0])):
                s = 0
                for k in range(len(other.mat)):
                    s += self.mat[i][k] * other.mat[k][j]
                row.append(s)
            result.append(row)
        return Matrix(result)
    def display(self):
        for row in self.mat:
            print(row)
r = int(input("Enter rows: "))
c = int(input("Enter columns: "))
print("Enter first matrix:")
mat1 = []
for i in range(r):
    row = list(map(int, input().split()))
    mat1.append(row)
print("Enter second matrix:")
mat2 = []
for i in range(r):
    row = list(map(int, input().split()))
    mat2.append(row)
m1 = Matrix(mat1)
m2 = Matrix(mat2)
print("Addition:")
(m1 + m2).display()
print("Subtraction:")
(m1 - m2).display()
print("Multiplication:")
(m1 * m2).display()