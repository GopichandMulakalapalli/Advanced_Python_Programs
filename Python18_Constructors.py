class Test:
    def __init__(self,p,q):
        self.a=p
        self.b=q
    def display(self):
        print(self.a)
        print(self.b)
t1=Test(1000,2000)
print(t1)
t1.display()

t2=Test(1234,4567)
t2.display()
