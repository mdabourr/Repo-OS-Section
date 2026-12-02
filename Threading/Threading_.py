
import threading
import time

def print1():
    print("Start of", threading.current_thread().name,"\n")
    time.sleep(10)
    print("End of", threading.current_thread().name,"\n")

def print2():
    time.sleep(5)
    print("Start of", threading.current_thread().name,"\n")
    time.sleep(10)
    print("End of", threading.current_thread().name,"\n")

a = threading.Thread(target=print1, name="Thread A ..............")
b = threading.Thread(target=print2, name="Thread B ..............")

a.start()
b.start()
