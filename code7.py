import threading

def greet():
    print("Hello from the thread 1")
def greet2():
    print("hello from thread 2")
def greet3():
    print("hello from thread 3")    
t1=threading.Thread(target=greet)
t2=threading.Thread(target=greet2)
t3=threading.Thread(target=greet3)
t1.start()
t2.start()
t3.start()
print("main program contines")

