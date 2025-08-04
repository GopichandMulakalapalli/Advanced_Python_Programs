# Static Variables of a Class we can Access Within the Class and outside of the class by using class name.
class Test:
    """ Sample Class To Test Static Variables"""
    a=1000
    b=2000
    def display(self):
        print(Test.a)
        print(Test.b)
t1=Test()
t1.display()
print(Test.a)
print(Test.b)