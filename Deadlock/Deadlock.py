
import threading
import time

Resource_1 = threading.Lock()
Resource_2 = threading.Lock()

def Thread_1():
    with Resource_1:
        print("thread 1 acquired res 1")
        time.sleep(1)
        print("thread 1 waiting for res 2")
        with Resource_2:
            print("thread 1 acquired res 2")
            time.sleep(1)
            print("date operation")

def Thread_2():
    with Resource_2:
        print("thread 2 acquired res 2")
        time.sleep(1)
        print("thread 2 waiting for res 1")
        with Resource_1:
            print("thread 2 acquired res 1")
            time.sleep(4)
            print("date operation")

a = threading.Thread(target=Thread_1)
b = threading.Thread(target=Thread_2)

a.start()
b.start()
