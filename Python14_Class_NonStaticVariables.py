class Test:
    def insert(self):
        self.a=1000
        self.b=2000
    def display(self):
        print(self.a)
        print(self.b)
t1=Test()
t1.insert()
t1.display()
print(t1.a)# Here t1 is reference variable
print(t1.b)