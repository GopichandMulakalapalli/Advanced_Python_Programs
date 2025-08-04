import pickle
fiobj=open("myfile1.txt","rb")
print(fiobj)
x=pickle.load(fiobj)
print(x)
print(type(x))
fiobj.close()