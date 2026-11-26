import threading

def greet(name,age):
    print("hello",name )
    print("age is",age)

t1=threading.Thread(target=greet,args=("Aarav",15))
t1.start()
t1.join()