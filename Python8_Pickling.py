# Pickling : The Concept of Converting Python Objects in the form of bite String Format and Storing into the file is known as a Pickling.
import pickle
fiobj=open("myfile1.txt","wb")
print(fiobj)
x=[[7788,'Scott',3000.00],[7902,'Blake',5000.00],[7369,'Smith',4000.00]]
pickle.dump(x,fiobj)
fiobj.close()
print("File is Closed")
