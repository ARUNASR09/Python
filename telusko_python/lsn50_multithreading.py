from time import sleep
from threading import *

class Hello(Thread):
    def run(self):
        for i in range(0,5):
            print("Hello")
            sleep(1)

class Hi(Thread):
    def run(self):
        for i in range(0,5):
            print("Hi")
            sleep(1)

hi1 = Hi()
hello1 = Hello()

hi1.start()
sleep(0.2)
hello1.start()

hi1.join() #main job waits for hi1 to complete
#hello1.join() #main job waits for hello1 to complete
print("Bye")
