class word:
    def __init__(self,s):
        self.s=s
    def __add__(self,other):
        print("concatenation:",self.s+other.s)
    def __eq__(self,other):
        if self.s==other.s:
            print("equal")
        else:
            print("not equal")
s1=input("enter first string: ")
s2=input("enter second string: ")
w1=word(s1)
w2=word(s2)
print(s1+s2)
print(s1==s2)