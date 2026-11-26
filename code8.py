import threading
import time

def task1():
    print(" task started")
    time.sleep(2)
    print("task completd")
def task2():
    print(" task started")
    time.sleep(5)
    print("task completd")
t1=threading.Thread(target=task1)
t2=threading.Thread(target=task2)

t1.start()
t1.join()
t2.start()
t2.join()
print("main program ended")